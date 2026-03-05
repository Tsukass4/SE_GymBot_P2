import sqlite3

# -----------------------------
# CONFIGURACION
# -----------------------------

ADMIN_PASSWORD = "gym123"

DB_NAME = "gym_knowledge.db"

# -----------------------------
# CREAR BASE DE DATOS
# -----------------------------

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS knowledge (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT UNIQUE,
        answer TEXT
    )
    """)

    # conocimiento inicial
    data = [
        ("horario", "El gimnasio abre de 6 AM a 10 PM."),
        ("costo", "La mensualidad cuesta $800 pesos."),
        ("ubicacion", "Estamos ubicados en Zapopan."),
        ("coaches", "Tenemos coaches de pesas, cardio y entrenamiento funcional."),
    ]

    for q, a in data:
        try:
            cursor.execute(
                "INSERT INTO knowledge (question, answer) VALUES (?, ?)",
                (q, a)
            )
        except:
            pass

    conn.commit()
    conn.close()

# -----------------------------
# BUSCAR RESPUESTA
# -----------------------------

def buscar_respuesta(pregunta):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT answer FROM knowledge WHERE question LIKE ?",
        ('%' + pregunta + '%',)
    )

    resultado = cursor.fetchone()

    conn.close()

    if resultado:
        return resultado[0]

    return None

# -----------------------------
# GUARDAR NUEVO CONOCIMIENTO
# -----------------------------

def guardar_conocimiento(pregunta, respuesta):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO knowledge (question, answer) VALUES (?, ?)",
        (pregunta, respuesta)
    )

    conn.commit()
    conn.close()
    
# -----------------------------
# MOSTRAR BASE DE CONOCIMIENTO
# -----------------------------
def mostrar_conocimiento():

    password = input("Ingrese contraseña de administrador: ")

    if password != ADMIN_PASSWORD:
        print("Bot: Contraseña incorrecta. Acceso denegado.\n")
        return

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM knowledge")
    datos = cursor.fetchall()

    print("\n========= BASE DE CONOCIMIENTO =========")
    print("{:<5} {:<20} {:<50}".format("ID", "PREGUNTA", "RESPUESTA"))
    print("-"*80)

    for fila in datos:
        print("{:<5} {:<20} {:<50}".format(fila[0], fila[1], fila[2]))

    print("-"*80)
    print()

    conn.close()

# -----------------------------
# CHAT
# -----------------------------

def chat():

    print("===================================")
    print("  Asistente del Gimnasio 💪")
    print("===================================")
    print("Hola! Puedes preguntarme cosas como:")
    print("- horario")
    print("- costo")
    print("- ubicacion")
    print("- coaches")
    print("Escribe 'salir' para terminar\n")

    while True:

        pregunta = input("Tu: ").lower()

        if pregunta == "salir":
            print("Bot: ¡Hasta luego!")
            break
        if pregunta == "ver base":
            mostrar_conocimiento()
            continue

        respuesta = buscar_respuesta(pregunta)

        if respuesta:

            print("Bot:", respuesta)

        else:

            print("Bot: No conozco la respuesta.")

            permiso = input(
                "Bot: ¿Quieres enseñarme la respuesta? (si/no): "
            ).lower()

            if permiso == "si":

                password = input("Ingrese contraseña de administrador: ")

                if password == ADMIN_PASSWORD:

                    nueva_respuesta = input(
                        "Escribe la respuesta correcta: "
                    )

                    guardar_conocimiento(pregunta, nueva_respuesta)

                    print("Bot: ¡Gracias! Ahora he aprendido algo nuevo.")

                else:

                    print("Bot: Contraseña incorrecta. No puedo guardar conocimiento.")

# -----------------------------
# MAIN
# -----------------------------

if __name__ == "__main__":

    init_db()

    chat()