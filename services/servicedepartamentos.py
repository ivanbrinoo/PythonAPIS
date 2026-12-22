import requests
from models.departamento import Departamento
class ServiceDepartamentos:
    def __init__(self):
        self.url = "https://apiejemplos2026a.azurewebsites.net/"

    def getDepartamentos(self):
        peticion = "api/Departamentos" 
        response = requests.get(f"{self.url}{peticion}")
        data = response.json()
        lista = []
        for elem in data:
            dept = Departamento()
            dept.idDepartamento = elem['idDepartamento']
            dept.nombre = elem['nombre']
            dept.localidad = elem['localidad']
            lista.append(dept)
        return lista

    def buscarDepartamento(self, id):
        peticion = f"api/Departamentos/{id}"
        response = requests.get(f"{self.url}{peticion}")
        data = response.json()
        dept = Departamento()
        dept.idDepartamento = data['idDepartamento']
        dept.nombre = data['nombre']
        dept.localidad = data['localidad']
        return dept

    def insertarDepartamento(self, id, nombre, localidad):
        peticion = "api/Departamentos"
        data = {
            "idDepartamento": id,
            "nombre": nombre,
            "localidad" : localidad
        }
        response = requests.post(f"{self.url}{peticion}", json=data)
        return response.status_code

    def eliminarDepartamento(self, id):
        peticion = f"api/Departamentos/{id}"
        response = requests.delete(f"{self.url}{peticion}")
        return response.status_code

    def modificarDepartamento(self, id, nombre, localidad):
        peticion = "api/Departamentos"
        dept = {
            "idDepartamento": id,
            "nombre": nombre,
            "localidad" : localidad
        }
        response = requests.put(f"{self.url}{peticion}", json=dept)
        return response.status_code
