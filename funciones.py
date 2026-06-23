import random
def mostrar_pregunta(pregunta):
    print(pregunta["pregunta: "])
            

def normalizar(texto):
    return texto.lower().strip()


def es_correcta(respuesta_usuario, respuesta_correcta):
    return normalizar(respuesta_usuario) == normalizar(respuesta_correcta)


def jugar_ronda(jugador, banco, n):
    puntaje = 0
    preguntas_elgi = random.sample(banco, n)
    print(f"\nTurno de {jugador}")
    for pregunta in preguntas_elgi:
        mostrar_pregunta(pregunta)
        
        respuesta_usuario = input("respuesta: ")
        if es_correcta(respuesta_usuario, pregunta["respuesta"]):
            print("Correcto")
            puntaje +=1
        else: 
            print(f"Su respuesta es incorrecta, la respuesta correcta era {pregunta[respuesta_usuario]} ")
            return puntaje

    


def mostrar_ranking(jugadores):
    jugadores_ordenados = sorted(jugadores, key=lambda jugador: jugador["puntaje"])
    