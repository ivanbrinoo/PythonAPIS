from services.servicedepartamentos import ServiceDepartamentos
print("Probando CRUD")
service = ServiceDepartamentos()
print("1.- Todos los departamentos")
print("2.- Buscar departamento")
print("3.- Insertar departamento")
print("4.- Eliminar departamento")
print("5.- Modificar departamento")
print("Seleccione una opcion: ")
opcion = int(input())
if opcion == 1:
    departamentos = service.getDepartamentos()
    for dept in departamentos:
        print(f"{dept.idDepartamento} - {dept.nombre} - {dept.localidad}")
elif opcion == 2:
    id = int(input("Ingrese el id del departamento:"))
    dept = service.buscarDepartamento(id)
    print(f"{dept.idDepartamento} - {dept.nombre} - {dept.localidad}")
elif opcion == 3:
    id = int(input ("Ingrese el id del departamento: "))
    nombre = input("Ingrese el nombre del departamento: ")
    localidad = input("Ingrese la localidad del departamento: ")
    service.insertarDepartamento(id, nombre, localidad)
    print("Departamento insertado")
elif opcion == 4:
    id = int(input("Ingrese el id del departamento a eliminar:"))
    respuesta = service.eliminarDepartamento(id)
    print(f"Respuesta API: {respuesta}")
elif opcion == 5:
    id = int(input("ID: "))
    nombre = input("Nombre: ")
    localidad = input("Localidad: ")
    respuesta = service.modificarDepartamento(id, nombre, localidad)
    print(f"Respuesta API: {respuesta}")

print("Fin de programa")