import requests
import json
print("Actualizando departamentos")
url = "https://apiejemplos2026a.azurewebsites.net/"
peticion = "api/Departamentos"
id = int(input("ID: "))
nombre = input("Nombre: ")
localidad = input("Localidad: ")

departamento = {
    "idDepartamento": id,
    "nombre": nombre,
    "localidad": localidad
}

response = requests.put(f"{url}{peticion}", json=departamento)
print(f"Respuesta del API: {response.status_code}")
print("Fin del programa")
