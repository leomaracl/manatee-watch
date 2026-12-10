import os
import time
import zipfile
from pathlib import Path

import requests

API = "https://api.gbif.org/v1/occurrence/download"
DATASET_KEY = "f4af0194-7169-4f91-92f2-49c4394d3eef"
BRONZE_DIR = Path("data/bronze/gbif/fwc_manatee_mortality")
POLL_SECONDS = 30
MAX_WAIT_SECONDS = 30 * 60
FAILED_STATUSES = {"FAILED", "KILLED", "CANCELLED"}


def request_download():
    user = os.environ["GBIF_USER"]
    body = {
        "creator": user,
        "notificationAddresses": [os.environ["GBIF_EMAIL"]],
        "sendNotification": True,
        "format": "DWCA",
        "predicate": {"type": "equals", "key": "DATASET_KEY", "value": DATASET_KEY},
    }
    resp = requests.post(f"{API}/request", json=body,
                         auth=(user, os.environ["GBIF_PWD"]), timeout=60)
    resp.raise_for_status()
    return resp.text.strip()

def wait_until_ready(key):
    waited = 0
    while waited < MAX_WAIT_SECONDS:
        resp = requests.get(f"{API}/{key}", timeout=60)
        resp.raise_for_status()
        status = resp.json()["status"]
        print(f"[{waited}s] status: {status}")

        if status == "SUCCEEDED":
            return
        if status in FAILED_STATUSES:
            raise RuntimeError(f"Download {key} terminou com status {status}")

        time.sleep(POLL_SECONDS)
        waited += POLL_SECONDS
    raise TimeoutError(f"Download {key} não ficou pronto em {MAX_WAIT_SECONDS}s")

def download_zip(key):
    out_dir = BRONZE_DIR / key
    out_dir.mkdir(parents=True, exist_ok=True)
    zip_path = out_dir / f"{key}.zip"
    tmp_path = zip_path.with_suffix(".zip.tmp")

    with requests.get(f"{API}/request/{key}.zip", stream=True, timeout=300) as resp:
        resp.raise_for_status()
        with open(tmp_path, "wb") as f:
            for chunk in resp.iter_content(chunk_size=1024 * 1024):
                f.write(chunk)
    tmp_path.rename(zip_path)

    with zipfile.ZipFile(zip_path) as z:
        z.extractall(out_dir)
    return out_dir

def main():
    key = request_download()
    print(f"Download solicitado: {key}")
    wait_until_ready(key)
    out_dir = download_zip(key)
    print(f"Pronto! Arquivos em {out_dir}")

if __name__ == "__main__":
    main()