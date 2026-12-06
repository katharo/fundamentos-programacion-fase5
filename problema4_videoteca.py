# ==============================================================================
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 4: Catálogo de Videoteca Digital
# ==============================================================================

def crear_catalogo():
    """
    Inicializa y retorna una matriz con al menos 7 títulos de la videoteca.
    Formato por fila: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    """
    catalogo = [
        ["Dune: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["Oppenheimer", 2023, 8.6, "Drama Histórico"],
        ["Interestelar", 2014, 8.7, "Ciencia Ficción"],
        ["Spider-Man: A través del Spider-Verso", 2023, 8.9, "Animación"],
        ["El Padrino", 1972, 9.2, "Crimen"],
        ["Parásitos", 2019, 8.5, "Suspenso"],
        ["El Niño y la Garza", 2023, 7.6, "Animación"],
        ["Matrix", 1999, 8.7, "Ciencia Ficción"]
    ]
    return catalogo


def contar_titulos_criterios(matriz_catalogo, umbral_calificacion, anio_limite):
    """
    Recorre la matriz del catálogo y cuenta cuántos títulos cumplen simultáneamente:
    - Calificación mayor o igual al umbral definido.
    - Año de lanzamiento mayor o igual al año límite establecido.
    """
    contador = 0
    titulos_encontrados = []

    for pelicula in matriz_catalogo:
        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]
        genero = pelicula[3]

        # Lógica de negocio: ambas condiciones deben cumplirse al mismo tiempo
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1
            titulos_encontrados.append(f"{titulo} ({anio}) - Calificación: {calificacion} [{genero}]")

    return contador, titulos_encontrados


def mostrar_catalogo(matriz_catalogo):
    """Muestra en consola el catálogo completo de forma organizada."""
    print("\n--- CATÁLOGO ACTUAL DE LA VIDEOTECA ---")
    for i, item in enumerate(matriz_catalogo, start=1):
        print(f"{i}. {item[0]} | Año: {item[1]} | Calificación: {item[2]}/10 | Género: {item[3]}")
    print("-" * 40)


def main():
    """Función principal que controla el flujo del programa."""
    catalogo = crear_catalogo()
    mostrar_catalogo(catalogo)

    print("\nIngrese los criterios de popularidad y actualidad:")
    
    # Solicitud de datos con validación básica
    while True:
        try:
            umbral_calificacion = float(input("-> Calificación mínima (1.0 a 10.0): "))
            if 1.0 <= umbral_calificacion <= 10.0:
                break
            else:
                print("Error: La calificación debe estar entre 1 y 10.")
        except ValueError:
            print("Error: Por favor ingrese un número válido (ej. 8.5).")

    while True:
        try:
            anio_limite = int(input("-> Año de lanzamiento mínimo (ej. 2020): "))
            if anio_limite > 1900:
                break
            else:
                print("Error: Ingrese un año válido mayor a 1900.")
        except ValueError:
            print("Error: Por favor ingrese un año en formato entero (ej. 2020).")

    # Ejecución de la función de conteo
    total, lista_coincidencias = contar_titulos_criterios(catalogo, umbral_calificacion, anio_limite)

    # Salida de resultados
    print("\n========================================")
    print("           INFORME DE RESULTADOS        ")
    print("========================================")
    print(f"Criterios aplicados: Calificación >= {umbral_calificacion} y Año >= {anio_limite}")
    print(f"Número total de títulos que cumplen ambos criterios: {total}")

    if total > 0:
        print("\nDetalle de los títulos encontrados:")
        for titulo in lista_coincidencias:
            print(f"  * {titulo}")
    else:
        print("\nNingún título del catálogo cumple con ambos criterios simultáneamente.")
    print("========================================\n")


# Punto de entrada del programa
if __name__ == "__main__":
    main()