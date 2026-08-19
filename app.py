import sqlite3
from datetime import date, time

def crear_tabla():
    try:
        conexion = sqlite3.connect('base_invernadero.db', detect_types=sqlite3.PARSE_DECLTYPES)
        cursor = conexion.cursor()

        cursor.execute('CREATE TABLE IF NOT EXISTS resultados (id_sensor INTEGER PRIMARY KEY, fecha DATE, hora TIME, temperatura REAL)')
        conexion.commit()
        print('La tabla resultados ha sido creada')

    except sqlite3.Error as e:
        print(f'Se produjo un error: {e}')

    finally:
        conexion.close()


def insertar_resultado(fecha, hora, temperatura):
    try:
        conexion = sqlite3.connect('base_invernadero.db', detect_types=sqlite3.PARSE_DECLTYPES)
        cursor = conexion.cursor()

        cursor.execute(f"INSERT INTO resultados (fecha, hora, temperatura) VALUES (?, ?, ?)",(fecha, hora, temperatura))
        conexion.commit()

    except sqlite3.Error as e:
        print(f'Se produjo un error: {e}')

    finally:
        conexion.close()


def ver_resultados():
    try:
        conexion = sqlite3.connect('base_invernadero.db')
        cursor = conexion.cursor()

        cursor.execute('SELECT * FROM resultados')

        results = cursor.fetchall()
        print(f'Resultados insertados:')
        for row in results:
            print(row)

    except sqlite3.Error as e:
        print(f'Se produjo un error: {e}')

    finally:
        conexion.close()


crear_tabla()
insertar_resultado('2023-10-06', '10:00:00', 25.5)
insertar_resultado('2023-09-30', '11:00:00', 26.0)
insertar_resultado('2023-10-10', '12:00:00', 25.7)
insertar_resultado('2023-10-05', '12:00:00', 27.9)
insertar_resultado('2023-10-03', '12:00:00', 29.8)
insertar_resultado('2023-10-04', '12:00:00', 23.2)
insertar_resultado('2023-10-02', '12:00:00', 28.2)
insertar_resultado('2023-10-06', '19:00:00', 22.2)
insertar_resultado('2023-10-02', '12:00:00', 26.2)
insertar_resultado('2023-09-30', '13:15:00', 28.2)
ver_resultados()

fecha_inicio = '2023-10-02'
fecha_fin = '2023-10-06'

try:
    conexion = sqlite3.connect('base_invernadero.db')
    cursor = conexion.cursor()

    cursor.execute("SELECT temperatura FROM resultados WHERE fecha = '2023-10-06'")

    results = cursor.fetchall()
    print(f'Temperaturas registradas el 2023-10-06:')
    for row in results:
        print(row)

except sqlite3.Error as e:
    print(f'Se produjo un error: {e}')

finally:
    conexion.close()


try:
    conexion = sqlite3.connect('base_invernadero.db')
    cursor = conexion.cursor()

    cursor.execute(
        "SELECT temperatura FROM resultados WHERE fecha BETWEEN '2023-10-02' AND '2023-10-06' ORDER BY fecha, hora")

    results = cursor.fetchall()
    print(f'Temperaturas entre 2023-10-02 y 2023-10-06:')
    for row in results:
        print(row)

except sqlite3.Error as e:
    print(f'Se produjo un error: {e}')

finally:
    conexion.close()


try:
    conexion = sqlite3.connect('base_invernadero.db')
    cursor = conexion.cursor()

    cursor.execute(
        "SELECT fecha, hora, temperatura FROM resultados WHERE temperatura > 27.0 ORDER BY fecha, hora")

    results = cursor.fetchall()
    print('Temperaturas mayores a 27.0:')
    for row in results:
        print(row)

except sqlite3.Error as e:
    print(f'Se produjo un error: {e}')

finally:
    conexion.close()

try:
    conexion = sqlite3.connect('base_invernadero.db')
    cursor = conexion.cursor()

    cursor.execute(
        "SELECT fecha, hora, temperatura FROM resultados WHERE temperatura < 27.0 ORDER BY fecha, hora")

    results = cursor.fetchall()
    print('Temperaturas menores a 27.0:')
    for row in results:
        print(row)

except sqlite3.Error as e:
    print(f'Se produjo un error: {e}')

finally:
    conexion.close()

try:
    conexion = sqlite3.connect('base_invernadero.db')
    cursor = conexion.cursor()

    cursor.execute(
        "SELECT AVG(temperatura) FROM resultados WHERE fecha BETWEEN '2023-10-02' AND '2023-10-06' ORDER BY fecha, hora")

    results = cursor.fetchall()
    print(f'Temperatura promedio entre 2023-10-02 y 2023-10-06:')
    for row in results:
        print(f'{row[0]:.2f}')

except sqlite3.Error as e:
    print(f'Se produjo un error: {e}')

finally:
    conexion.close()