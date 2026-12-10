import json
from datetime import date
from pathlib import Path
import requests
import shutil

URL = "https://gis.myfwc.com/mapping/rest/services/Open_Data/Manatee_Carcass_Recovery_locations_in_Florida/MapServer/32/query"
PAGE_SIZE = 2000
BRONZE_DIR = Path("data/bronze/fwc/manatee_carcass")
MAX_PAGES = 50

def fetch_page(offset):
    params = {
        "where": "1=1",
        "outFields":"*",
        "returnGeometry":"false",
        "orderByFields":"OBJECTID",
        "resultOffset": offset,
        "resultRecordCount": PAGE_SIZE,
        "f":"json",
    }
    resp = requests.get(URL, params=params, timeout=60)
    resp.raise_for_status()
    return resp.json()

def main():
    out_dir = BRONZE_DIR / f"ingestion_date={date.today().isoformat()}"
    tmp_dir = out_dir.with_name(out_dir.name + "__tmp")

    # 1. começa limpo (sobra de rodada que falhou)
    if tmp_dir.exists():
        shutil.rmtree(tmp_dir)
    tmp_dir.mkdir(parents=True)

    # 2. baixa tudo na pasta temporária
    offset, page, total = 0, 0, 0
    while True:
        if page >= MAX_PAGES:
            raise RuntimeError(f"Passou de {MAX_PAGES} páginas: possível loop infinito")

        data = fetch_page(offset)
        file_path = tmp_dir / f"page_{page:03d}.json"
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f)

        n = len(data["features"])
        total += n
        print(f"{file_path.name}: {n} registros")

        if not data.get("exceededTransferLimit"):
            break
        offset += PAGE_SIZE
        page += 1

    # 3. publica: só chega aqui se tudo deu certo
    if out_dir.exists():
        shutil.rmtree(out_dir)
    tmp_dir.rename(out_dir)

    print(f"Total: {total} registros em {page + 1} páginas -> {out_dir}")

if __name__ == "__main__":
    main()