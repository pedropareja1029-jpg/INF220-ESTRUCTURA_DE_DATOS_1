from time import perf_counter_ns


def busqueda_normal(estructura, key):
    inicio = perf_counter_ns()

    resultado = estructura.buscar_normal(key)

    fin = perf_counter_ns()

    tiempo = fin - inicio

    return resultado, tiempo


def busqueda_indexada(estructura, key):
    inicio = perf_counter_ns()

    resultado = estructura.buscar_indexado(key)

    fin = perf_counter_ns()

    tiempo = fin - inicio

    return resultado, tiempo


def mostrar_resultados(estructura, key):
    normal, tiempo_normal = busqueda_normal(
        estructura, key
    )

    indexado, tiempo_indexado = busqueda_indexada(
        estructura, key
    )

    print("\n RESULTADOS DE BUSQUEDA ")

    if normal is not None:
        print("Busqueda normal:", normal.value)
    else:
        print("Busqueda normal: No encontrado")

    if indexado is not None:
        print("Busqueda indexada:", indexado.value)
    else:
        print("Busqueda indexada: No encontrado")

    print("Tiempo normal:", tiempo_normal, "ns")
    print("Tiempo indexado:", tiempo_indexado, "ns")

    if tiempo_indexado > 0:
        diferencia = tiempo_normal / tiempo_indexado
        print("Relacion de tiempos:", round(diferencia, 2), "veces")

