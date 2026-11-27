# ============================================================
# SISTEMA DE VENTAS - RUCAM (FASE II - PERSISTENCIA EN ARCHIVOS)
# Problema resuelto: Control de ventas, consulta de archivos
# `.txt`, registro de operaciones con fecha en tupla y manejo
# seguro de errores para el negocio RUCAM.
# ============================================================

import os
import time

# Nombre del negocio
NOMBRE_NEGOCIO = "RUCAM"

# Catálogo inicial de productos y precios
PRODUCTOS = [
    "Maruchan",
    "Queso Oaxaca",
    "Huevo por kilo",
    "Sabritas",
    "Rollo de papel suelto",
    "Cigarros sueltos"
]

PRECIOS = [20, 25, 46, 22, 14, 8]

# Menú principal representado como matriz (lista de listas)
MENU = [
    ["1", "Registrar venta"],
    ["2", "Ver archivos .txt disponibles"],
    ["3", "Leer un archivo .txt"],
    ["4", "Crear un archivo .txt nuevo"],
    ["5", "Agregar registro a un archivo .txt"],
    ["6", "Consultar resumen de ventas del turno"],
    ["7", "Salir"]
]


def pedir_usuario():
    """Solicita y valida el nombre o nickname del usuario."""
    while True:
        nombre = input("\nIngresa tu nombre o nickname: ").strip()
        if nombre != "":
            return nombre.title()
        print("Error: el nombre o nickname no puede quedar vacío.")


def mostrar_bienvenida(usuario):
    """Muestra un mensaje de bienvenida formal armado con operaciones de strings."""
    saludo = "Bienvenido/a, " + usuario + " al sistema de " + NOMBRE_NEGOCIO.upper()
    print("\n" + "=" * 45)
    print(f"{saludo}")
    print(f"Operador activo: {usuario.upper()} | Negocio: {NOMBRE_NEGOCIO}")
    print("=" * 45)


def pantalla_carga(duracion_max=2.5):
    """Muestra 'carga de pantalla' y solo los porcentajes sin superar 5 segundos."""
    # Limita la duración a max 5 segundos por requerimiento del proyecto
    duracion = min(duracion_max, 5.0)
    pasos = 10
    pausa = duracion / pasos

    print("\ncarga de pantalla")
    for paso in range(1, pasos + 1):
        porcentaje = paso * 10
        print(f"{porcentaje}%")
        time.sleep(pausa)


def capturar_fecha():
    """Solicita una fecha dd/mm/aaaa (solo año 2026) y la devuelve en tupla."""
    while True:
        entrada = input("Ingresa la fecha de operación (dd/mm/aaaa): ").strip()
        partes = entrada.split("/")

        # Verifica que existan exactamente día, mes y año
        if len(partes) != 3:
            print("Error: usa el formato dd/mm/aaaa (ejemplo: 26/11/2026).")
            continue

        try:
            dia = int(partes[0])
            mes = int(partes[1])
            anio = int(partes[2])

            if anio != 2026:
                print("Error: solo se permite el año 2026.")
                continue

            if not (1 <= dia <= 31 and 1 <= mes <= 12):
                print("Error: día o mes fuera de un rango válido.")
                continue

            # Guarda la fecha exactamente como tupla sin paréntesis
            Fecha = dia, mes, anio
            return Fecha
        except ValueError:
            print("Error: la fecha debe contener solo números separados por '/'.")


def formatear_fecha(Fecha):
    """Convierte la tupla Fecha = dia, mes, anio a texto dd/mm/aaaa."""
    dia, mes, anio = Fecha
    return f"{dia:02d}/{mes:02d}/{anio}"


def simular_inactividad():
    """Simula 10 minutos de inactividad con un for y pregunta si desea continuar."""
    print("\nNo detecté opción seleccionada. Simulando inactividad...")
    for minuto in range(1, 11):
        print(f"  ... {minuto} min de inactividad simulada")
        time.sleep(0.25)

    while True:
        respuesta = input("\n¿Deseas continuar en el menú? (si/no): ").strip().lower()
        if respuesta == "si":
            return True
        elif respuesta == "no":
            return False
        print("Respuesta no válida. Escribe exactamente 'si' o 'no'.")


def mostrar_menu():
    """Dibuja el menú principal recorriendo la matriz MENU."""
    print("\n" + "=" * 42)
    print(f"       MENÚ PRINCIPAL - {NOMBRE_NEGOCIO}")
    print("=" * 42)
    for fila in MENU:
        clave = fila[0]
        descripcion = fila[1]
        print(f"  [{clave}] {descripcion:<34}")
    print("=" * 42)
    print("(Presiona Enter en blanco para simular inactividad)")


def asegurar_archivos_base(Fecha):
    """Crea los 4 archivos .txt base de RUCAM si aún no existen en la carpeta."""
    fecha_txt = formatear_fecha(Fecha)
    archivos_iniciales = {
        "ventas.txt": f"# Registro de ventas de {NOMBRE_NEGOCIO} (iniciado el {fecha_txt})\n",
        "inventario.txt": (
            "# Producto,Precio_Unitario,Stock_Inicial\n"
            "Maruchan,20,30\n"
            "Queso Oaxaca,25,15\n"
            "Huevo por kilo,46,20\n"
            "Sabritas,22,25\n"
            "Rollo de papel suelto,14,18\n"
            "Cigarros sueltos,8,50\n"
        ),
        "corte_caja.txt": f"# Cortes de caja - {NOMBRE_NEGOCIO} ({fecha_txt})\n",
        "bitacora_operacion.txt": f"# Bitácora de operación - {NOMBRE_NEGOCIO} ({fecha_txt})\n"
    }

    for nombre_archivo, contenido_inicial in archivos_iniciales.items():
        try:
            if not os.path.exists(nombre_archivo):
                with open(nombre_archivo, "w", encoding="utf-8") as archivo:
                    archivo.write(contenido_inicial)
        except (PermissionError, OSError) as error:
            print(f"Aviso al preparar '{nombre_archivo}': {error}")


def obtener_archivos_txt():
    """Devuelve una lista ordenada con los archivos .txt de la carpeta actual."""
    try:
        archivos = [
            nombre for nombre in os.listdir(".")
            if os.path.isfile(nombre) and nombre.lower().endswith(".txt")
        ]
        archivos.sort()
        return archivos
    except PermissionError:
        print("Error: no hay permisos para listar la carpeta actual.")
        return []


def listar_archivos():
    """Muestra los archivos .txt disponibles en la carpeta del proyecto."""
    archivos = obtener_archivos_txt()
    print("\n--- ARCHIVOS .TXT DISPONIBLES ---")
    if not archivos:
        print("No se encontraron archivos .txt en esta carpeta.")
        return
    for indice, nombre in enumerate(archivos, start=1):
        print(f"{indice}. {nombre}")


def leer_archivo():
    """Permite elegir un archivo (por número o nombre) y muestra su contenido."""
    archivos = obtener_archivos_txt()
    listar_archivos()

    seleccion = input("\nEscribe el nombre o número del archivo a leer: ").strip()
    if seleccion == "":
        print("Error: no ingresaste ningún nombre o número de archivo.")
        return

    # Permite elegir por índice si el usuario escribe un número de la lista
    if seleccion.isdigit():
        idx = int(seleccion) - 1
        if 0 <= idx < len(archivos):
            nombre_archivo = archivos[idx]
        else:
            print("Error: ese número no corresponde a ningún archivo de la lista.")
            return
    else:
        nombre_archivo = seleccion
        if not nombre_archivo.lower().endswith(".txt"):
            nombre_archivo = nombre_archivo + ".txt"

    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
        print("\n" + "-" * 40)
        print(f"Contenido de '{nombre_archivo}':")
        print("-" * 40)
        if contenido.strip() == "":
            print("(El archivo está vacío)")
        else:
            print(contenido)
        print("-" * 40)
    except FileNotFoundError:
        print(f"Error: el archivo '{nombre_archivo}' no existe. Revisa el nombre.")
    except PermissionError:
        print(f"Error: no tienes permiso para leer '{nombre_archivo}'.")
    except IsADirectoryError:
        print(f"Error: '{nombre_archivo}' es una carpeta, no un archivo.")
    except UnicodeDecodeError:
        print(f"Error: no se pudo decodificar '{nombre_archivo}' en UTF-8.")


def crear_archivo_nuevo(Fecha, usuario):
    """Crea un archivo .txt nuevo e incluye automáticamente la fecha en tupla."""
    fecha_txt = formatear_fecha(Fecha)
    nombre_base = input("\nNombre para el nuevo archivo .txt: ").strip()

    if nombre_base == "":
        print("Error: debes indicar un nombre para el archivo.")
        return

    if not nombre_base.lower().endswith(".txt"):
        nombre_archivo = nombre_base + ".txt"
    else:
        nombre_archivo = nombre_base

    # Evita nombres con separadores de ruta inválidos o carpetas
    if "/" in nombre_archivo or "\\" in nombre_archivo:
        print("Error: escribe solo el nombre del archivo dentro de la carpeta del proyecto.")
        return

    if os.path.exists(nombre_archivo):
        print(f"Aviso: '{nombre_archivo}' ya existe. Usa la opción 5 para agregar registros.")
        return

    nota_inicial = input("Escribe una nota o encabezado inicial: ").strip()
    if nota_inicial == "":
        nota_inicial = "Registro inicial del sistema"

    try:
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            archivo.write(f"Fecha: {fecha_txt} | Tupla: {Fecha} | Usuario: {usuario}\n")
            archivo.write(f"Detalle: {nota_inicial}\n")
        print(f"Archivo '{nombre_archivo}' creado correctamente con fecha {fecha_txt}.")
    except PermissionError:
        print(f"Error: permiso denegado al crear '{nombre_archivo}'.")
    except IsADirectoryError:
        print(f"Error: '{nombre_archivo}' corresponde a una carpeta.")
    except OSError as error:
        print(f"Error del sistema al crear '{nombre_archivo}': {error}")


def anexar_registro_archivo(nombre_archivo, texto_registro, Fecha, usuario):
    """Agrega un registro al final de un archivo existente sin borrar su contenido."""
    fecha_txt = formatear_fecha(Fecha)
    try:
        # Se usa modo "a" para conservar registros anteriores
        with open(nombre_archivo, "a", encoding="utf-8") as archivo:
            archivo.write(f"[{fecha_txt}] ({usuario}) {texto_registro}\n")
        return True
    except FileNotFoundError:
        print(f"Error: el archivo '{nombre_archivo}' no existe.")
        return False
    except PermissionError:
        print(f"Error: no tienes permiso para escribir en '{nombre_archivo}'.")
        return False
    except IsADirectoryError:
        print(f"Error: '{nombre_archivo}' es una carpeta, no un archivo.")
        return False
    except OSError as error:
        print(f"Error al escribir en '{nombre_archivo}': {error}")
        return False


def menu_agregar_registro(Fecha, usuario):
    """Permite elegir un archivo .txt y agregarle un nuevo registro con fecha."""
    listar_archivos()
    destino = input("\nNombre o número del archivo donde agregarás el registro: ").strip()
    if destino == "":
        print("Error: no especificaste un archivo.")
        return

    archivos = obtener_archivos_txt()
    if destino.isdigit():
        idx = int(destino) - 1
        if 0 <= idx < len(archivos):
            nombre_archivo = archivos[idx]
        else:
            print("Error: número de archivo fuera de rango.")
            return
    else:
        nombre_archivo = destino if destino.lower().endswith(".txt") else destino + ".txt"

    if not os.path.exists(nombre_archivo):
        print(f"Error: '{nombre_archivo}' no existe. Créalo primero en la opción 4.")
        return

    texto = input("Escribe el registro a agregar: ").strip()
    if texto == "":
        print("Error: el registro no puede estar vacío.")
        return

    if anexar_registro_archivo(nombre_archivo, texto, Fecha, usuario):
        print(f"Registro agregado en '{nombre_archivo}' con fecha {formatear_fecha(Fecha)}.")


def registrar_venta(Fecha, usuario, total_dia, contador_ventas):
    """Registra una venta de productos de RUCAM, calcula cambio y guarda en ventas.txt."""
    print("\n========== REGISTRAR VENTA ==========")
    total_compra = 0
    cantidades = [0] * len(PRODUCTOS)
    detalle_items = []

    for i in range(len(PRODUCTOS)):
        print(f"\nProducto: {PRODUCTOS[i]} | Precio: ${PRECIOS[i]}")
        while True:
            try:
                cantidad = int(input("Cantidad que desea comprar (0 si no lleva): "))
                if cantidad >= 0:
                    cantidades[i] = cantidad
                    break
                print("Error: la cantidad no puede ser negativa.")
            except ValueError:
                print("Error: ingresa un número entero válido.")

        if cantidades[i] > 0:
            importe = PRECIOS[i] * cantidades[i]
            total_compra += importe
            detalle_items.append(f"{PRODUCTOS[i]} x{cantidades[i]} (${importe})")

    if total_compra <= 0:
        print("\nNo se registró la venta porque no se seleccionaron productos.")
        return total_dia, contador_ventas

    print("\n===================================")
    print("         RESUMEN DE COMPRA")
    print("===================================")
    for item in detalle_items:
        print(f"  - {item}")
    print("-----------------------------------")
    print(f"Total a pagar: ${total_compra}")

    # Reglas de RUCAM: solo Efectivo (1) o Tarjeta bancaria (2)
    while True:
        print("\nForma de pago (no se aceptan transferencias):")
        print("  1. Efectivo")
        print("  2. Tarjeta bancaria")
        try:
            opcion_pago = int(input("Selecciona una opción (1 o 2): "))
            if opcion_pago == 1:
                forma_pago = "Efectivo"
                break
            elif opcion_pago == 2:
                forma_pago = "Tarjeta bancaria"
                break
            else:
                print("Opción inválida: elige 1 para Efectivo o 2 para Tarjeta bancaria.")
        except ValueError:
            print("Error: ingresa 1 o 2.")

    cambio = 0
    if forma_pago == "Efectivo":
        while True:
            try:
                pago_recibido = float(input("Monto recibido en efectivo ($): "))
                if pago_recibido >= total_compra:
                    cambio = round(pago_recibido - total_compra, 2)
                    break
                print(f"El monto debe ser mayor o igual al total (${total_compra}).")
            except ValueError:
                print("Error: ingresa un monto numérico válido.")

    total_dia += total_compra
    contador_ventas += 1

    resumen_linea = (
        f"Venta #{contador_ventas} | Total: ${total_compra} | "
        f"Pago: {forma_pago} | Cambio: ${cambio} | "
        f"Artículos: {', '.join(detalle_items)}"
    )
    anexar_registro_archivo("ventas.txt", resumen_linea, Fecha, usuario)

    print("\n===================================")
    print("          VENTA REGISTRADA")
    print("===================================")
    print(f"Negocio: {NOMBRE_NEGOCIO}")
    print(f"Fecha: {formatear_fecha(Fecha)}")
    print(f"Total pagado: ${total_compra}")
    print(f"Forma de pago: {forma_pago}")
    if forma_pago == "Efectivo":
        print(f"Cambio a entregar: ${cambio}")
    print("Guardado en: ventas.txt")
    print("===================================")

    return total_dia, contador_ventas


def consultar_resumen(total_dia, contador_ventas, Fecha, usuario):
    """Muestra el resumen acumulado del turno y permite guardarlo en corte_caja.txt."""
    print("\n===================================")
    print(f"    RESUMEN DE VENTAS - {NOMBRE_NEGOCIO}")
    print("===================================")
    print(f"Fecha de operación: {formatear_fecha(Fecha)}")
    print(f"Número de ventas realizadas: {contador_ventas}")
    print(f"Total acumulado: ${total_dia}")

    if contador_ventas > 0:
        promedio = round(total_dia / contador_ventas, 2)
        print(f"Promedio por venta: ${promedio}")
    else:
        promedio = 0
        print("Todavía no se han registrado ventas en este turno.")
    print("===================================")

    guardar = input("¿Deseas guardar este corte en corte_caja.txt? (si/no): ").strip().lower()
    if guardar == "si":
        linea_corte = (
            f"Corte de caja | Ventas: {contador_ventas} | "
            f"Total: ${total_dia} | Promedio: ${promedio}"
        )
        if anexar_registro_archivo("corte_caja.txt", linea_corte, Fecha, usuario):
            print("Corte registrado en 'corte_caja.txt'.")


def ejecutar_programa():
    """Controla el ciclo de inicio, sesión del usuario y menú principal."""
    while True:
        usuario = pedir_usuario()
        mostrar_bienvenida(usuario)
        pantalla_carga(2.5)
        Fecha = capturar_fecha()
        asegurar_archivos_base(Fecha)
        anexar_registro_archivo(
            "bitacora_operacion.txt",
            "Inicio de sesión en el sistema",
            Fecha,
            usuario
        )

        total_dia = 0
        contador_ventas = 0
        volver_al_inicio = False

        while True:
            mostrar_menu()
            opcion = input("Selecciona una opción: ").strip()

            # Enter vacío dispara la simulación de inactividad de 10 minutos
            if opcion == "":
                continuar = simular_inactividad()
                if not continuar:
                    volver_al_inicio = True
                    break
                continue

            if opcion == "1":
                total_dia, contador_ventas = registrar_venta(
                    Fecha, usuario, total_dia, contador_ventas
                )
            elif opcion == "2":
                listar_archivos()
            elif opcion == "3":
                leer_archivo()
            elif opcion == "4":
                crear_archivo_nuevo(Fecha, usuario)
            elif opcion == "5":
                menu_agregar_registro(Fecha, usuario)
            elif opcion == "6":
                consultar_resumen(total_dia, contador_ventas, Fecha, usuario)
            elif opcion == "7":
                anexar_registro_archivo(
                    "bitacora_operacion.txt",
                    f"Cierre de sesión (Ventas: {contador_ventas}, Total: ${total_dia})",
                    Fecha,
                    usuario
                )
                print(f"\nGracias por utilizar el sistema de {NOMBRE_NEGOCIO}. ¡Hasta pronto!")
                return
            else:
                print("\nOpción no válida. Intenta nuevamente.")

        if not volver_al_inicio:
            break


if __name__ == "__main__":
    ejecutar_programa()