def leer_opcion():
    try:
        opcion = int(input("Ingrese opción: "))
    except ValueError:
        opcion = 0
    if opcion < 1 or opcion > 6:
        opcion = 0
    return opcion


def buscar_codigo(diccionario, codigo):
    for clave in diccionario:
        if clave == codigo:
            return True
    return False


def unidades_categoria(herramientas, bodega, categoria):
    total_unidades = 0
    for codigo in herramientas:
        categoria_herramienta = herramientas[codigo][1]
        if categoria_herramienta.lower() == categoria.lower():
            if buscar_codigo(bodega, codigo):
                total_unidades = total_unidades + bodega[codigo][1]
    print("El total de unidades disponibles es:", total_unidades)


def busqueda_precio(herramientas, bodega, p_min, p_max):
    herramientas_encontradas = []
    for codigo in bodega:
        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]
        if precio >= p_min and precio <= p_max and unidades != 0:
            nombre = herramientas[codigo][0]
            herramientas_encontradas.append(nombre + "--" + codigo)
    herramientas_encontradas.sort()
    if len(herramientas_encontradas) == 0:
        print("No hay herramientas en ese rango de precios.")
    else:
        print("Las herramientas encontradas son:", herramientas_encontradas)


def actualizar_precio(bodega, codigo, nuevo_precio):
    if buscar_codigo(bodega, codigo):
        bodega[codigo][0] = nuevo_precio
        return True
    return False


def validar_codigo(codigo):
    return codigo.strip() != ""


def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_categoria(categoria):
    return categoria.strip() != ""


def validar_subcategoria(subcategoria):
    return subcategoria.strip() != ""


def validar_marca(marca):
    return marca.strip() != ""


def validar_pais_origen(pais_origen):
    return pais_origen.strip() != ""


def validar_es_electrica(es_electrica):
    return es_electrica.lower() == "s" or es_electrica.lower() == "n"


def validar_precio(precio):
    return precio > 0


def validar_unidades(unidades):
    return unidades >= 0


def agregar_herramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, pais_origen, es_electrica, precio, unidades):
    if buscar_codigo(herramientas, codigo):
        return False
    herramientas[codigo] = [nombre, categoria, subcategoria, marca, pais_origen, es_electrica]
    bodega[codigo] = [precio, unidades]
    return True


def eliminar_herramienta(herramientas, bodega, codigo):
    if buscar_codigo(herramientas, codigo) and buscar_codigo(bodega, codigo):
        del herramientas[codigo]
        del bodega[codigo]
        return True
    return False

herramientas = {
    'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
    'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
    'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
    'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
    'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
    'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True]
}

bodega = {
    'H001': [89990, 8],
    'H002': [12990, 15],
    'H003': [149990, 3],
    'H004': [199990, 0],
    'H005': [34990, 6],
    'H006': [79990, 4]
}

programa_activo = True

while programa_activo:
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")
    print("=====================================")
    opcion = leer_opcion()

    if opcion == 1:
        categoria_consultada = input("Ingrese categoría a consultar: ")
        unidades_categoria(herramientas, bodega, categoria_consultada)

    elif opcion == 2:
        rango_valido = False
        while not rango_valido:
            try:
                precio_minimo = int(input("Ingrese precio mínimo: "))
                precio_maximo = int(input("Ingrese precio máximo: "))
                if precio_minimo < 0 or precio_minimo > precio_maximo:
                    print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
                else:
                    rango_valido = True
            except ValueError:
                print("Debe ingresar valores enteros")
        busqueda_precio(herramientas, bodega, precio_minimo, precio_maximo)

    elif opcion == 3:
        actualizar_otro = True
        while actualizar_otro:
            codigo_ingresado = input("Ingrese código de la herramienta: ").strip().upper()
            precio_valido = False
            while not precio_valido:
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if validar_precio(nuevo_precio):
                        precio_valido = True
                    else:
                        print("No se puede ingresar eso, el precio debe ser mayor que cero")
                except ValueError:
                    print("No se puede ingresar eso, el precio debe ser un número entero")
            precio_actualizado = actualizar_precio(bodega, codigo_ingresado, nuevo_precio)
            if precio_actualizado:
                print("Precio actualizado")
            else:
                print("El código no existe")
            respuesta_valida = False
            while not respuesta_valida:
                respuesta = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if respuesta == "s":
                    respuesta_valida = True
                elif respuesta == "n":
                    respuesta_valida = True
                    actualizar_otro = False
                else:
                    print("No se puede ingresar eso, debe responder s o n")

    elif opcion == 4:
        codigo_valido = False
        while not codigo_valido:
            codigo_nuevo = input("Ingrese código de la herramienta: ").strip().upper()
            if validar_codigo(codigo_nuevo):
                codigo_valido = True
            else:
                print("No se puede ingresar eso, el código no puede estar vacío")

        nombre_valido = False
        while not nombre_valido:
            nombre_nuevo = input("Ingrese nombre: ").strip()
            if validar_nombre(nombre_nuevo):
                nombre_valido = True
            else:
                print("No se puede ingresar eso, el nombre no puede estar vacío")

        categoria_valida = False
        while not categoria_valida:
            categoria_nueva = input("Ingrese categoría: ").strip()
            if validar_categoria(categoria_nueva):
                categoria_valida = True
            else:
                print("No se puede ingresar eso, la categoría no puede estar vacía")

        subcategoria_valida = False
        while not subcategoria_valida:
            subcategoria_nueva = input("Ingrese subcategoría: ").strip()
            if validar_subcategoria(subcategoria_nueva):
                subcategoria_valida = True
            else:
                print("No se puede ingresar eso, la subcategoría no puede estar vacía")

        marca_valida = False
        while not marca_valida:
            marca_nueva = input("Ingrese marca: ").strip()
            if validar_marca(marca_nueva):
                marca_valida = True
            else:
                print("No se puede ingresar eso, la marca no puede estar vacía")

        pais_valido = False
        while not pais_valido:
            pais_nuevo = input("Ingrese país de origen: ").strip()
            if validar_pais_origen(pais_nuevo):
                pais_valido = True
            else:
                print("No se puede ingresar eso, el país de origen no puede estar vacío")

        electrica_valida = False
        while not electrica_valida:
            respuesta_electrica = input("¿Es eléctrica? (s/n): ").strip()
            if validar_es_electrica(respuesta_electrica):
                electrica_valida = True
            else:
                print("No se puede ingresar eso, debe responder s o n")
        if respuesta_electrica.lower() == "s":
            es_electrica_nueva = True
        else:
            es_electrica_nueva = False

        precio_valido = False
        while not precio_valido:
            try:
                precio_nuevo = int(input("Ingrese precio: "))
                if validar_precio(precio_nuevo):
                    precio_valido = True
                else:
                    print("No se puede ingresar eso, el precio debe ser mayor que cero")
            except ValueError:
                print("No se puede ingresar eso, el precio debe ser un número entero")

        unidades_validas = False
        while not unidades_validas:
            try:
                unidades_nuevas = int(input("Ingrese unidades: "))
                if validar_unidades(unidades_nuevas):
                    unidades_validas = True
                else:
                    print("No se puede ingresar eso, las unidades deben ser mayores o iguales a cero")
            except ValueError:
                print("No se puede ingresar eso, las unidades deben ser un número entero")

        herramienta_agregada = agregar_herramienta(herramientas, bodega, codigo_nuevo, nombre_nuevo, categoria_nueva, subcategoria_nueva, marca_nueva, pais_nuevo, es_electrica_nueva, precio_nuevo, unidades_nuevas)
        if herramienta_agregada:
            print("Herramienta agregada")
        else:
            print("El código ya existe")

    elif opcion == 5:
        codigo_eliminar = input("Ingrese código de la herramienta a eliminar: ").strip().upper()
        herramienta_eliminada = eliminar_herramienta(herramientas, bodega, codigo_eliminar)
        if herramienta_eliminada:
            print("Herramienta eliminada")
        else:
            print("El código no existe")

    elif opcion == 6:
        programa_activo = False
        print("Programa finalizado.")

    else:
        print("Debe seleccionar una opción válida")

