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