import requests
import json
print("Inicio de programa de insertar APIS en python")
url = "https://apiejemplos2026a.azurewebsites.net/"
peticion = "api/Departamentos"
id = int(input("ID Departamento: "))
nombre = input("Nombre: ")
localidad = input("Localidad: ")
departamento = {
    "idDepartamento" : id,
    "nombre" : nombre,
    "localidad": localidad
}
response = requests.post(f"{url}{peticion}", json=departamento)
print(f"Respuesta del API:  {response.status_code}")
print("Fin del programa")
