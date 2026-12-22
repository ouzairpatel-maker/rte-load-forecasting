from pathlib import Path 
import requests
departments=[75,69,44,67,13,59,31,33]
Periods=["2010-2019", "previous-2020-2024", "latest-2025-2026"]
def download_file(url, destination):
    final = Path(destination)
    temp = Path(destination + ".part")
    if not final.exists():
        final.parent.mkdir(parents=True, exist_ok=True)
        response = requests.get(url, timeout=60, stream= True)
        response.raise_for_status()
        
        with open(destination + ".part", "wb") as output:
            for piece in response.iter_content(chunk_size=1000000, decode_unicode=False):
               output.write(piece)
        temp.replace(final)
        print("finish")

    else: 
        print(f"Already download: {final}")
    return 
def main():
    download_file(url = "https://www.data.gouv.fr/api/1/datasets/r/6637991e-c4d8-4cd6-854e-ce33c5ab49d5", destination= "data/raw/jours_feries.csv")
    download_file(url = "https://www.data.gouv.fr/api/1/datasets/r/72c72414-a2d8-4dc5-b699-ff70eb6b4c4c", destination= "data/raw/eco2mix.csv")
    for i in range(len(departments)):
        for k in range(len(Periods)):
            name = f"H_{departments[i]}_{Periods[k]}.csv.gz"
            url = f'https://meteofrance.s3.sbg.io.cloud.ovh.net/data/synchro_ftp/BASE/HOR/{name}'
            download_file(url= url, destination= f"data/raw/{name}")
if __name__ == "__main__":
    main()  