import os
from Modulo_Input import *
from Modulo_Reglas import *
import json

def mostrar_menu(opciones):
    for i in range(len(opciones)):
        print(f"{i+1}. {opciones[i]}")

def selaccionar_opcion(opciones):
    opcion_selectionada = int(input("Ingrese una opcion: "))
    return opcion_selectionada


def main():

    deportes = {"rugby": {"puntaje" : 0}, 
                "futbol": {"puntaje" : 0},
                "waterpolo": {"puntaje" : 0},
                "taichi": {"puntaje" : 0},
                "rapel": {"puntaje" : 0}, 
                "yoga": {"puntaje" : 0}, 
                "boxeo": {"puntaje" : 0}, 
                "tenis": {"puntaje" : 0},
                "ciclismo": {"puntaje" : 0},
                "natacion":{"puntaje" : 0}
                }

    seguir = "S"
    usuarios = 0
    
    # Cuestionario General
    print("Responda:  1  o  2 ")
    nuevo_usuario = input("Nuevo usuario: 1. Ingresar Usuario preguardado / 2. Responder Cuestionario: ")
    while nuevo_usuario != "1" and nuevo_usuario != "2":
        print("ERROR... Responda  1  o  2 ")
        nuevo_usuario = input("Nuevo usuario: 1. Ingresar Usuario preguardado / 2. Responder Cuestionario: ")
    if nuevo_usuario == "1":
        print("Ingrese la direccion del archivo JSON")
        usuario_path = input("Direccion: ")
        usuario_cargado = cargar_usuario_json(usuario_path)

        nombre = usuario_cargado["nombre_usuario"]
        interes = usuario_cargado["interes"]
        contacto = usuario_cargado["contacto"]
        disposicion_equipo = usuario_cargado["disposicion_equipo"]
        tiempo_libre = usuario_cargado["tiempo_libre"]
        presupuesto = usuario_cargado["presupuesto"]
        intensidad = usuario_cargado["intensidad"]
        entorno = usuario_cargado["entorno"]
        lesion = usuario_cargado["lesion"]
        tipo_lesion = usuario_cargado["tipo_lesion"]
        intensidad_lesion = usuario_cargado["intensidad_lesion"]
        altura = usuario_cargado["altura"]
        peso = usuario_cargado["peso"]
        edad = usuario_cargado["edad"]
    else:
        nombre = input ("Ingrese su Nombre de Usuario: ")

        interes = cuestionario_interes()
        contacto = cuestionario_contacto()
        disposicion_equipo = cuestionario_disposicion_equipo()
        tiempo_libre = cuestionario_tiempo_libre()
        presupuesto = cuestionario_presupuesto()
        intensidad = cuestionario_intensidad()
        entorno = cuestionario_entorno()
        lesion = cuestionario_lesion()
        
        if lesion == "N":
            tipo_lesion = None
            intensidad_lesion = None
        else:
            tipo_lesion = cuestionario_tipo_lesion(lesion)
            intensidad_lesion = cuestionario_intensidad_lesion(lesion)
        altura = ingresar_altura()
        peso = ingresar_peso()
        edad = ingresar_edad()

        usuario_actual = recolectar_respuestas_post_cuestionario(nombre, interes, contacto, disposicion_equipo, tiempo_libre, presupuesto, intensidad, entorno, lesion, tipo_lesion, intensidad_lesion, altura, peso, edad)
        guardar_respuestas_json_local(usuario_actual)

        # Fin del cuestionario general
    while seguir == "S":
        
        # MENU
        lista_opciones = [
        "Calcular IMC",
        "Cuidado de lesiones",
        "Intensidad recomendada",
        "Lista rapida de recomendaciones",
        "Lugares recomendados",
        "Deporte con el que intercalar",
        "Entrenamiento segun presupuesto disponible",
        "Entrenamiento segun tiempo disponible",
        "Recomendacion de grupo para entrenamiento",
        "Promediar resultados",
        "Salir"
        ]

        mostrar_menu(lista_opciones)
        seleccion = selaccionar_opcion(lista_opciones)
        match seleccion:
            case 1:
                calcular_estado_fisico(altura, peso, edad)
                regla_1_dic(deportes, altura, peso, edad)
                imc = calcular_imc (altura, peso)
                print(f"Tu IMC = {imc}")
            case 2:
                if lesion == "S":
                    print(regla_2_dic(deportes, tipo_lesion, intensidad_lesion))
                else:
                    print("No hay lesiones registradas")
            case 3:
                print(regla_3_mensaje(interes, tiempo_libre, intensidad))
                regla_3_contadores_dic(deportes, interes)
            case 4:
                print(regla_4(intensidad_lesion, lesion, contacto, disposicion_equipo, intensidad)) 
            case 5:
                print(regla_5_v2(entorno, disposicion_equipo, interes))
                regla_5_contadores_dic(deportes, entorno, disposicion_equipo, interes)
            case 6:
                print(regla_6(intensidad, tiempo_libre, lesion))
            case 7:
                print(regla_7_v2(entorno, presupuesto, interes))
                regla_7_contadores_dic(deportes, entorno, presupuesto, interes)
            case 8:
                print(regla_8_dic(tiempo_libre, interes, entorno, deportes ))
            case 9:
                if lesion == "S":
                    print(regla_9_lesiones_dic(disposicion_equipo, interes, deportes))
                else:
                    print(regla_9_no_lesiones_dic(disposicion_equipo, interes, deportes))
            case 10:
                print(calcular_puntaje_final_dic(deportes))
                grafico_dic(deportes)
            case 11:
                print("salir")
                seguir = "N"
            case "":
                pass 

        usuarios +=1

        os.system("pause")
        os.system("cls")

if __name__ == "__main__":
    main()

