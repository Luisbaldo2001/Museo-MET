from Departamentos import Departamento
from Nacionalidad import Nacionalidad
from Obras import Obras
import requests
import pandas as pd
from PIL import Image

class Museo:
    def __init__(self):
        pass

    def star(self):

        self.definir_departamentos()
        self.definir_nacionalidades()

        while True:

            menu = input("Bienvenido al museo MET, seleccone una opcion\n1-Departamentos\n2-Obras por nacionalidades\n3-Buscar obras por artista\n")

            if menu == "1":
                for dep in self.departamentos:
                    dep.show()
                    print()

                opcion = (input("Introduzca '1' si desea conocer las obras de las departamentos\nIntroduzca '2' si desea salir al menu principal\n"))
                while opcion not in  ['1','2']:
                    print("Opcion invalida")
                    opcion = (input("Introduzca '1' si desea conocer las obras de las departamentos\nIntroduzca '2' si desea salir al menu principal\n"))
                
                if opcion == "1":

                    id_de = input("Introduzca el ID del departamento de interes\n")

                    while not id_de.isnumeric():
                        print("numero invalido, intente nuevamente")
                        id_de = input("Introduzca el ID del departamento de interes\n")

                    self.obras_departamento(id_de)

                    if self.obrasxdepart == []:
                        print("Id invalido, intente nuevamente")
                    
                    else:
                        for mostar in self.obrasxdepart:
                            mostar.resumen()
                            print()

                        respuesta = input("Introduzca '1' si desea conocer los detalle de alguna obra en especifico\nIntroduzca '2' si desea volver al menu principal\n")
                        while respuesta not in ['1','2']:
                            print("Opcion invalida")
                            respuesta = input("Introduzca '1' si desea conocer los detalle de alguna obra en especifico\nIntroduzca '2' si desea volver al menu principal\n")

                        if respuesta == "1":

                            id_details = (input("Introduzca el Id de la obra que le interese: \n"))
                            while not id_details.isnumeric():
                                print("Numero invalido, intente nuevamente")
                                id_details = (input("Introduzca el Id de la obra que le interese: \n"))

                            id_obra = int(id_details)

                            for detalle in self.obrasxdepart:
                                if id_obra == detalle.id:
                                    obra_imagen = detalle
                                    detalle.show()

                            ans = input("Introduzca '1' si desea ver la imagen de la obra, '2' si desea finalizar:\n")
                            while ans not in ['1','2']:
                                print("Opcion invalida, debe marca '1' o '2'")
                                ans = input("Introduzca '1' si desea ver la imagen de la obra, '2' si desea finalizar:\n")

                            if ans == "1":
                                self.image(obra_imagen)
  
                                 
            elif menu == "2":
                for nat in self.nacionalidades:
                    nat.show()
                    print()

                while True:

                    opcion = input("Introduzca '1' si desea conocer las obras por nacionalidades\nIntroduzca '2' si desea salir al menu principal\n")

                    if opcion == "1":

                        numero = int(input("Introduzca el numero de la nacionalidad que le interese conocer obras: \n"))

                        for num in self.nacionalidades:
                            if numero == num.cuenta:

                                self.obras_por_nacionalidad(num.nation.lower())

                                for paint in self.obras_nacionalidad:
                                    paint.resumen()
                                    print()

                        decide = input("Introduzca '1' si desea conocer los detalle de alguna obra en especifico\nIntroduzca '2' si desea volver al menu principal\n ")

                        if decide == "1":

                            idxobra = int(input("Introduzca el ID de la obra que desee obtener informacion:\n"))

                            for ids in self.obras_nacionalidad:
                                if idxobra == ids.id:
                                    img = ids
                                    ids.show()

                                    ans = input("Introduzca '1' si desea ver la imagen de la obra, '2' si desea finalizar:\n")
                                    while ans not in ['1','2']:
                                        print("Opcion invalida, debe marca '1' o '2'")
                                        ans = input("Introduzca '1' si desea ver la imagen de la obra, '2' si desea finalizar:\n")

                                    if ans == "1":
                                        self.image(img)
                            break

                        elif decide == "2":
                            break
                            
                        else:
                            print ("Opcion invalida, debes marcar 1 o 2")

                    elif opcion == "2":
                        break

                    else:
                        print ("Opcion invalida, debes marcar 1 o 2")

            elif menu == "3":

                opcio = input("Introduzca duzca '1' si desea buscar un artista, '2' si desea volver al menu princiapl\n" )
                while opcio not in ['1','2']:
                    print("Introduzco una opcion no valida, introduzca '1' o '2'")
                    opcio = input("Introduzca duzca '1' si desea buscar un artista\n'2' si desea volver al menu princiapl\n" )

                if opcio == '1':
                    artista = input("Introduza el nombre del artista:\n")

                    self.obras_artista(artista)

                    for pait in self.obras_por_artista:
                        pait.resumen()
                        print()

                    an = input("Introduzca '1' si desea conocer los detalle de alguna obra en especifico\nIntroduzca '2' si desea volver al menu principal\n ")
                    while an not in ['1','2']:
                        print("Introduzco una opcion no valida, introduzca '1' o '2'")
                        an = input("Introduzca '1' si desea conocer los detalle de alguna obra en especifico\nIntroduzca '2' si desea volver al menu principal\n ")

                    if an == "1":
                        obid = int(input("Introduzca el ID de la obra que desea tener mas detalle:\n"))
                        for goib in self.obras_por_artista:
                            if obid == goib.id:
                                you = goib 
                                goib.show()

                        op = input("Introduzca '1' si desea ver la imagen de la obra, '2' si desea finalizar:\n")
                        while op not in ['1','2']:
                            print("Opcion invalida, debe marca '1' o '2'")
                            op = input("Introduzca '1' si desea ver la imagen de la obra, '2' si desea finalizar:\n")

                        if op =='1':
                            self.image(you)



    def definir_departamentos(self):

        self.departamentos = []
       
        response = requests.get("https://collectionapi.metmuseum.org/public/collection/v1/departments")
        data_departamentos = response.json()

        for depar in data_departamentos["departments"]:
            self.departamentos.append(Departamento(depar["departmentId"], depar["displayName"]))

    def obras_departamento(self, id_depar):

        self.obrasxdepart = []

        response = requests.get(f"https://collectionapi.metmuseum.org/public/collection/v1/search?departmentId={id_depar}&q=*&hasImages=true")
        
        if response.status_code==200:
        
            data_ids_obras = response.json()["objectIDs"]

        if not data_ids_obras:
            self.obrasxdepart = []
            return
        
        else:

            for id in data_ids_obras:
                resp = requests.get(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{id}")
                data_obras_depart = resp.json()

                constituents = data_obras_depart.get("constituents")

                if constituents and len(constituents) > 0:
                    artist_name = constituents[0].get("name", "Desconocido")
                else:
                    artist_name = "Desconocido"

                self.obrasxdepart.append(Obras(data_obras_depart["objectID"], data_obras_depart["title"], artist_name, data_obras_depart["artistNationality"], data_obras_depart["artistBeginDate"], data_obras_depart["artistEndDate"], data_obras_depart["department"], data_obras_depart["classification"], data_obras_depart["accessionYear"], data_obras_depart["primaryImageSmall"]))
        
    def definir_nacionalidades(self):

        data_nacionalidades = pd.read_csv('CH_Nationality_List_20171130_v1.csv', 
                               header = None)

        self.nacionalidades = []

        cuenta = 0

        for nation in data_nacionalidades[0]:
            if nation == "Nationality":
             pass
            else:
             nationality = nation
             cuenta +=1
             self.nacionalidades.append(Nacionalidad(cuenta,nationality))

    def obras_por_nacionalidad(self, nacionalidad):

        self.obras_nacionalidad = []

        response = requests.get(f"https://collectionapi.metmuseum.org/public/collection/v1/search?artistOrCulture=true&q={nacionalidad}")
        data_ids_obras_artistas = response.json()

        for ids in data_ids_obras_artistas["objectIDs"]:
            respo = requests.get(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{ids}")
            info_obra = respo.json()

            constituents = info_obra.get("constituents")

            if constituents and len(constituents) > 0:
                artist_name = constituents[0].get("name", "Desconocido")
            else:
                artist_name = "Desconocido"

            self.obras_nacionalidad.append(Obras(info_obra["objectID"], info_obra["title"], artist_name, info_obra["artistNationality"], info_obra["artistBeginDate"], info_obra["artistEndDate"], info_obra["department"], info_obra["classification"], info_obra["accessionYear"], info_obra["primaryImageSmall"]))

        
    def obras_artista(self, artista):
        self.obras_por_artista = []

        response =  requests.get(f"https://collectionapi.metmuseum.org/public/collection/v1/search?artistOrCulture=true&q={artista}")
        id_obras_artista = response.json()


        for id in id_obras_artista["objectIDs"]:
        
            resp = requests.get(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{id}")
            info_obra = resp.json()

            constituents = info_obra.get("constituents")

            if constituents and len(constituents) > 0:
             artist_name = constituents[0].get("name", "Desconocido")
            else:
             artist_name = "Desconocido"

            object_id = None

            if "objectID" not in info_obra:
                object_id = "No presenta ID"
            else:
                object_id = info_obra["objectID"]

            if "title" not in info_obra:
                title = "Sin titulo"
            else:
                title = info_obra["title"]

            if "artistNationality" not in info_obra:
                nacion = "No identificado"
            else:
                nacion = info_obra["artistNationality"]

            if "artistBeginDate" not in info_obra:
                nacimiento = "Sin registro"
            else:
                nacimiento = info_obra["artistBeginDate"]

            if "artistEndDate" not in info_obra:
                chao = "Sin registro"
            else:
                chao = info_obra["artistEndDate"]

            if "department" not in info_obra:
                depart = "Sin registro"
            else:
                depart = info_obra["department"]
                

            self.obras_por_artista.append(Obras(object_id, title, artist_name, nacion, nacimiento, chao, depart, info_obra.get("classification", "Sin clasificacion"), info_obra.get("accessionYear", "Sin ano"), info_obra.get("primaryImageSmall", "")))


    def image(self, obra):

        imagen_url = obra.imagen

        if imagen_url is None or imagen_url == "":
            print("Imagen no dispoible")

        else:
            imagen_nombre = obra.id

        nombre_archivo_destino = self.guardar_imagen_url(imagen_url, imagen_nombre) 
        img = Image.open(nombre_archivo_destino) 
        img.show()



    def guardar_imagen_url(self, url, nombre_archivo):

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
            print(f"Imagen guardada exitosamente como '{nombre_archivo_final}'")

        except requests.exceptions.RequestException as e:
            print(f"Error al hacer el request: {e}")

        except IOError as e:
            print(f"Error al escribir el archivo: {e}")
        return nombre_archivo_final














        

        

            



    









        

        






