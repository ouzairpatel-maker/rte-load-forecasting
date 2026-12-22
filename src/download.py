from pathlib import Path 
import requests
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
        print(f"Already dowlaod: {final}")
    return 
download_file(url = "https://www.data.gouv.fr/api/1/datasets/r/6637991e-c4d8-4cd6-854e-ce33c5ab49d5", destination= "data/raw/jours_feries.csv")
download_file(url = "https://www.data.gouv.fr/api/1/datasets/r/72c72414-a2d8-4dc5-b699-ff70eb6b4c4c", destination= "data/raw/eco2mix.csv")

    