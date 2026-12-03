atletas = []


def validar_nombre(nombre):
    if nombre.strip() != '':
        return True
    else:
        return False


def validar_edad(edad):
    try:
        edad = int(edad)

        if edad > 0:
            return True
        else:
            return False

    except ValueError:
        return False


def validar_rendimiento(rendimiento):
    try:
        rendimiento = float(rendimiento)

        if rendimiento >= 0 and rendimiento <= 10:
            return True
        else:
            return False

    except ValueError:
        return False


def agregar_atleta(lista):
    nombre = input('Ingrese el nombre del atleta: ')

    if validar_nombre(nombre) == False:
        print('El nombre no puede estar vacio')
        return

    edad = input('Ingrese la edad del atleta: ')

    if validar_edad(edad) == False:
        print('La edad debe ser un numero entero mayor que cero')
        return

    rendimiento = input('Ingrese el rendimiento del atleta: ')

    if validar_rendimiento(rendimiento) == False:
        print('El rendimiento debe estar entre 0.0 y 10.0')
        return

    atleta = {
        'nombre': nombre.strip(),
        'edad': int(edad),
        'rendimiento': float(rendimiento),
        'activo': False
    }

    lista.append(atleta)
    print('Atleta agregado correctamente')


def buscar_atleta(lista, nombre):
    for i in range(len(lista)):
        if lista[i]['nombre'].lower() == nombre.strip().lower():
            return i

    return -1


def eliminar_atleta(lista):
    nombre = input('Ingrese el nombre del atleta que desea eliminar: ')

    posicion = buscar_atleta(lista, nombre)

    if posicion != -1:
        del lista[posicion]
        print('Atleta eliminado correctamente')
    else:
        print('El atleta no se encuentra registrado')


def actualizar_estado(lista):
    for atleta in lista:
        if atleta['rendimiento'] >= 7.5:
            atleta['activo'] = True
        else:
            atleta['activo'] = False

    print('Estados actualizados correctamente')


def mostrar_atletas(lista):
    actualizar_estado(lista)

    print('\n====== LISTA DE ATLETAS ======')

    if len(lista) == 0:
        print('No hay atletas registrados')
    else:
        for atleta in lista:
            print('Nombre:', atleta['nombre'])
            print('Edad:', atleta['edad'])
            print('Rendimiento:', atleta['rendimiento'])

            if atleta['activo'] == True:
                print('Estado: ACTIVO')
            else:
                print('Estado: INACTIVO')

            print('********************************')


def main():
    print('========== MENU PRINCIPAL ==========')
    print('1.- Agregar atleta')
    print('2.- Buscar atleta')
    print('3.- Eliminar atleta')
    print('4.- Actualizar estado')
    print('5.- Mostrar atletas')
    print('6.- Salir')
    print('====================================')


def opcion_menu():
    while True:
        try:
            opcion = int(input('Ingrese una opcion: '))

            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print('Debe ingresar una opcion entre 1 y 6')

        except ValueError:
            print('Debe ingresar un numero entero')


while True:
    main()
    opcion = opcion_menu()

    if opcion == 1:
        agregar_atleta(atletas)

    elif opcion == 2:
        nombre = input('Ingrese el nombre del atleta que desea buscar: ')
        posicion = buscar_atleta(atletas, nombre)

        if posicion != -1:
            print('Atleta encontrado')
            print('Nombre:', atletas[posicion]['nombre'])
            print('Edad:', atletas[posicion]['edad'])
            print('Rendimiento:', atletas[posicion]['rendimiento'])
            print('Activo:', atletas[posicion]['activo'])
        else:
            print('El atleta no se encuentra registrado')

    elif opcion == 3:
        eliminar_atleta(atletas)

    elif opcion == 4:
        actualizar_estado(atletas)

    elif opcion == 5:
        mostrar_atletas(atletas)

    elif opcion == 6:
        print('Saliendo del programa...')
        break
