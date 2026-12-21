import requests
import json
print("Inicio de programa de APIS en python")
url = "https://apiejemplos2026a.azurewebsites.net/"
peticion = "api/empleados"
response = requests.get(f"{url}{peticion}")
transformado = response.json()
for emp in transformado:
    print(f"{emp['idEmpleado']} - {emp['apellido']} - {emp['oficio']} - {emp['salario']}")
print("Fin del programa")