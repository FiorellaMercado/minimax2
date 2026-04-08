import os
import random
import time

def posicion_inicial(filas,columnas):
    pos_raton=(0,0)
    pos_gato=(filas-1, columnas-1)
    return (pos_raton,pos_gato)


def imprimir_tablero(gato,raton):
    for i in range(filas):
        for j in range(columnas):
            if gato[0] == i and gato[1] == j and raton[0] == i and raton[1] == j:
                print("💀", end=" ")
            elif gato[0]==i and gato[1]==j:
                print("🐱", end=" ")
            elif raton[0]==i and raton[1]==j:
                print("🐭", end=" ")
            else:
                print("🔲", end=" ")
        print("")


def find_posible_moves(posicion):
    list_posible_moves=[]
    f=posicion[0]   
    c=posicion[1]
    list_moves=[(f-1,c), (f+1,c), (f,c-1), (f,c+1)]
    for move in list_moves:
        if 0<=move[0]<filas and 0<=move[1]<columnas:
            list_posible_moves.append(move)
    return list_posible_moves


def es_fin(animal,adversario):
    return animal[0]==adversario[0] and animal[1]==adversario[1]


def evaluacion(pos_gato,pos_raton):
    if es_fin(pos_gato,pos_raton):
        return 100
    return -distancia_manhatan(pos_gato,pos_raton)


def distancia_manhatan(animal,adversario):
    return abs(animal[0]-adversario[0]) + abs(animal[1]-adversario[1])


def arbol(pos_gato,pos_raton,turno, profundidad):

    if es_fin(pos_gato,pos_raton) or profundidad==0:
        return evaluacion(pos_gato,pos_raton)
    else:
        if turno=="gato":
            nuevo_turno="raton"
            mejor_valor=-1000000
            list_posible_moves=find_posible_moves(pos_gato)  

            if len(list_posible_moves)==0:
                return evaluacion(pos_gato,pos_raton)

            for move in list_posible_moves:
                hoja=arbol(move, pos_raton, nuevo_turno, profundidad-1)
                if hoja>mejor_valor:
                    mejor_valor=hoja
            return mejor_valor

        else:
            nuevo_turno="gato"
            mejor_valor=1000000
            list_posible_moves=find_posible_moves(pos_raton)  

            if len(list_posible_moves)==0:
                return evaluacion(pos_gato,pos_raton)

            for move in list_posible_moves:
                hoja=arbol(pos_gato, move, nuevo_turno, profundidad-1)
                if hoja<mejor_valor:
                    mejor_valor=hoja         
            return mejor_valor


def aplicar_movimiento(pos_gato,pos_raton, turno, profundidad):

    if turno=="gato":
        list_posible_moves=find_posible_moves(pos_gato) 

        if len(list_posible_moves)==0:
            return pos_gato

        mejor_puntaje=-10000000000
        mejor_move=pos_gato

        for move in list_posible_moves:
            puntaje=arbol(move, pos_raton, "raton", profundidad-1)
            if puntaje>mejor_puntaje:
                mejor_puntaje=puntaje
                mejor_move=move

        return mejor_move 

    else:
        list_posible_moves=find_posible_moves(pos_raton) 

        if len(list_posible_moves)==0:
            return pos_raton

        mejor_puntaje=10000000000
        mejor_move=pos_raton

        for move in list_posible_moves:
            puntaje=arbol(pos_gato, move, "gato", profundidad-1)
            if puntaje<mejor_puntaje:
                mejor_puntaje=puntaje
                mejor_move=move

        return mejor_move



os.system("cls") 
print("Dimensión del tablero")
filas=int(input("Ingresa la cantidad de filas (>2): "))
columnas=int(input("Ingresa la cantidad de columnas (>2): "))

os.system("cls") 
print("Apuesta... ¿quién ganará?")
apuesta = input("Elige (gato/raton): ")


posiciones=posicion_inicial(filas, columnas)
pos_gato=posiciones[1]
pos_raton=posiciones[0]


if filas>6 and columnas>6:
    profundidad=3
    cant_turnos=10
else:
    profundidad=4
    cant_turnos=6

turno="raton"

con_break=False
raton_tonto=True


for i in range(3):
    os.system("cls")
    print("")
    print(f"Cargando{(i+1)*'.'}") 
    time.sleep(0.5)
    os.system("cls") 


for i in range(cant_turnos):
    
    imprimir_tablero(pos_gato, pos_raton)
    print("")
    print(f"Turno N°{i+1} : {turno}")
   
    time.sleep(1.5)
    os.system("cls") 

    if raton_tonto==True and turno=="raton":
        lista=find_posible_moves(pos_raton)
        pos_raton=random.choice(lista)
        raton_tonto=False
        turno="gato"

    else:
        if turno=="gato":
            pos_gato=aplicar_movimiento(pos_gato,pos_raton,turno,profundidad)
            turno="raton"

        else:
            pos_raton=aplicar_movimiento(pos_gato,pos_raton,turno,profundidad)
            turno="gato"

    if es_fin(pos_gato, pos_raton):
        con_break=True
        break


imprimir_tablero(pos_gato, pos_raton)   

if con_break==False:
    print("")
    if apuesta=="raton":
        print("Ganaste!")
    elif apuesta=="gato":
        print("Perdiste!")
    
    print("Ganó el ratón, el gato no lo atrapó!")

else:
    print("")
    if apuesta=="gato":
        print("Ganaste!")
    elif apuesta=="raton":
        print("Perdiste!")

    print("Ganó el gato")
    
print("")