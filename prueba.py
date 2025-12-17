#import pandas as pd
#from Nacionalidad import Nacionalidad

#data_nacionalidades = pd.read_csv('CH_Nationality_List_20171130_v1.csv',                               header = None)

#nacionalidades = []


#for nation in data_nacionalidades[0]:
    #if nation == "Nationality":
     #   pass
  #  else:
   #     nationality = nation
    #    nacionalidades.append(Nacionalidad(nationality))


#for naci in nacionalidades:
 #   naci.show()

#from Obras import Obras
#import requests

#nacionalidad = input(" nacionalidad: ")

#obras_nacionalidad = []

#response = requests.get(f"https://collectionapi.metmuseum.org/public/collection/v1/search?artistOrCulture=true&q={nacionalidad}")
#data_ids_obras_artistas = response.json()

#for ids in data_ids_obras_artistas["objectIDs"]:
    #respo = requests.get(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{ids}")
    #info_obra = respo.json()

    #constituents = info_obra.get("constituents")

    #if constituents and len(constituents) > 0:
        #artist_name = constituents[0].get("name", "Desconocido")
    #else:
        #artist_name = "Desconocido"

        #obras_nacionalidad.append(Obras(info_obra["objectID"], info_obra["title"], artist_name, info_obra["artistNationality"], info_obra["artistBeginDate"], info_obra["artistEndDate"], info_obra["department"], info_obra["classification"], info_obra["accessionYear"], info_obra["primaryImage"]))


#for obras in obras_nacionalidad:
    #obras.resumen()

import requests
from PIL import Image

def guardar_imagen_url(url, nombre_archivo):

    try:
        response = requests.get(url, stream = True)
        response.raise_for_status()

        content_type = response.headers.get('Content-Type')
        extension = 'png'

        if content_type:
            if 'image/png' in content_type:
                extension = '.png'
            elif 'image/jpeg' in content_type:
                extension = '.jpg'
            elif 'image/svg+xml' in content_type:
                extension = '.svg'

        nombre_archivo_final = f"{nombre_archivo}{extension}"

        with open (nombre_archivo_final,'wb') as file:
            for chunk in response.iter_content(chunk_size = 8192):
                file.write(chunk)
        print(f"Imagen guardada exotosamente como '{nombre_archivo_final}'")

    except requests.exceptions.RequestException as e:
        print(f"Error al hacer el request: {e}")

    except IOError as e:
        print(f"Error al escribir el archivo: {e}")
    return nombre_archivo_final

api_url = "https://images.metmuseum.org/CRDImages/ep/original/DT1567.jpg" 

nombre_archivo_destino = "logo_aleatorio" 

nombre_archivo_destino=guardar_imagen_url(api_url, 
nombre_archivo_destino) 
img = Image.open(nombre_archivo_destino) 
img.show() 

