import requests
import json
print("Inicio de programa de eliminar departamentos")
url = "https://apiejemplos2026a.azurewebsites.net/"
id = int(input("Ingrese el id del departamento: "))
peticion = "api/Departamentos/"
response = requests.delete(f"{url}{peticion}{id}")
print("Fin del programa")


      