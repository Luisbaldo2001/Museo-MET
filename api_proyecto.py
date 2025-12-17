import requests
import json

def main():

    for i in range(100, 102):
        response = requests.get(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/300")

        if response.status_code == 200:
            #print("Request exitoso")

            data = response.json()
            print(data["title"])
            #print(json.dumps(data, indent=4))

        else: 
            print(f"el requests es fallido con el codigo {response.status_code}")

main()


