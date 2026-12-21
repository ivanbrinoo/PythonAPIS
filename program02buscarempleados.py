import requests
import json
print("Inicio de programa de Buscar Empleados")
url = "https://apiejemplos2026a.azurewebsites.net/"
id = int(input("Ingrese el id del empleado: "))
peticion = f"api/empleados/{id}"
response = requests.get(f"{url}{peticion}")
empleado = response.json()
print(f"El empleado con id {id} es: {empleado['apellido']} - { empleado['oficio']}")
print("Fin del programa")
