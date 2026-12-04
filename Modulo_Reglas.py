from Modulo_Input import *
import json

def convertidor_mayusculas (cadena:str):
    aux = ''
    for i in range (len(cadena)):
        caracter = cadena[i]
        if cadena[i] >= "a" and cadena[i] <="z":
            orden = ord(cadena[i]) - 32
            caracter = chr(orden)
        aux += caracter
    return aux 

def buscar_indice(lista:list, buscar):

    for i in range(0, len(lista),1):
        if buscar == lista[i]:
            indice = i
    return indice

#region REGLA 1
def peso_recomendado(edad:int, peso:int ):
    if edad >= 70:
        if peso < 75:
            peso_general = "bajo"
        elif peso <= 95:
            peso_general = "regular"
        else:
            peso_general = "alto"
    elif edad >= 50:
        if peso < 75:
            peso_general = "bajo"
        elif peso <= 95:
            peso_general = "regular"
        else:
            peso_general = "alto"
    elif edad >= 30:
        if peso < 70:
            peso_general = "bajo"
        elif peso <= 90:
            peso_general = "regular"
        else:
            peso_general = "alto"
    elif edad >= 18:
        if peso < 50:
            peso_general = "bajo"
        elif peso <= 85:
            peso_general = "regular"
        else:
            peso_general = "alto"
    return peso_general

def altura_recomendada(altura:int):
    if altura < 135:
        altura_general = "muy bajo"
    elif altura <= 150:
        altura_general = "bajo"
    elif altura <= 165:
        altura_general = "regular"
    elif altura <= 180:
        altura_general = "alto"
    else:
        altura_general = "muy alto"
    return altura_general

def calcular_estado_fisico(altura, peso, edad):
    altura_general = altura_recomendada(altura)
    peso_general = peso_recomendado(peso, edad)
    estado_fisico = calcular_imc(altura, peso)

    if altura_general == "muy bajo":
        if peso_general == "bajo":
            estado_fisico = 50
        elif peso_general == "regular":
            estado_fisico = 75
        elif peso_general == "alto":
            estado_fisico = 50
    elif altura_general == "bajo":
        if peso_general == "bajo":
            estado_fisico = 65
        elif peso_general == "regular":
            estado_fisico = 85
        elif peso_general == "alto":
            estado_fisico = 65
    elif altura_general == "regular":
        if peso_general == "bajo":
            estado_fisico = 70
        elif peso_general == "regular":
            estado_fisico = 100
        elif peso_general == "alto":
            estado_fisico = 70
    elif altura_general == "alto":
        if peso_general == "bajo":
            estado_fisico = 65
        elif peso_general == "regular":
            estado_fisico = 85
        elif peso_general == "alto":
            estado_fisico = 65
    elif altura_general == "muy alto":
        if peso_general == "bajo":
            estado_fisico = 50
        elif peso_general == "regular":
            estado_fisico = 75
        elif peso_general == "alto":
            estado_fisico = 50
    return estado_fisico


def regla_1( listas_puntajes, listas_nombres):
    resultado = calcular_estado_fisico()
    if resultado >= 85:
        listas_puntajes[buscar_indice(listas_nombres, "rugby")] += 3
        listas_puntajes[buscar_indice(listas_nombres, "rapel")]  += 1
    elif resultado >= 65:
        listas_puntajes[buscar_indice(listas_nombres, "futbol")]  += 3
        listas_puntajes[buscar_indice(listas_nombres, "tenis")]  += 1
    else:
        listas_puntajes[buscar_indice(listas_nombres, "yoga")]  += 3
        listas_puntajes[buscar_indice(listas_nombres, "natacion")]  += 1

def regla_1_dic(diccionario, altura, peso, edad):
    resultado = calcular_estado_fisico(altura, peso, edad)
    if resultado >= 85:
        diccionario["rugby"]["puntaje"] += 3
        diccionario["rapel"]["puntaje"] += 1
    elif resultado >= 65:
        diccionario["futbol"]["puntaje"] += 3
        diccionario["tenis"]["puntaje"] += 1
    else:
        diccionario["yoga"]["puntaje"] += 3
        diccionario["natacion"]["puntaje"] += 1

def calcular_imc(altura, peso):
    altura_mts = altura / 100
    imc = peso / (altura_mts ** 2)
    return imc

def calcular_peso_idael(altura):
    peso_ideal = (altura/100)**2 * 22
    return peso_ideal

def clasificar_imc(altura, peso):
    imc = calcular_imc(altura, peso)
    if imc < 16:
        clasificacion_imc = "muy bajo"
    elif imc <= 18.4:
        clasificacion_imc = "bajo"
    elif imc <= 24.9:
        clasificacion_imc = "regular"
    elif imc <= 29.9:
        clasificacion_imc = "alto"
    else:
        clasificacion_imc = "muy alto"
    return clasificacion_imc

def clasificarpeso_ideal(altura, peso):
    imc = calcular_imc(altura, peso)
    peso_ideal = calcular_peso_idael(altura, peso)
    if imc < 18.5:
        mensaje_peso_ideal = f"Peso ideal recomendado: {peso_ideal} kg"
    elif imc > 24.9:
        mensaje_peso_ideal = f"Peso ideal recomendado: {peso_ideal} kg"
    return mensaje_peso_ideal







#region REGLA 2


def regla_2_dic(diccionario, tipo_lesion, intensidad_lesion):  
        
    mensaje_regla_2 = "Felicidades, le deseamos q siga con una buena salud sin lesiones" 
    if tipo_lesion == "D":
        if intensidad_lesion == "A":
            mensaje_regla_2 = "Debido a tu condicion cardiaca se aconseja mantener un ritmo suave y poca exigencia fisica"
        elif intensidad_lesion == "B":
            mensaje_regla_2 = "Debido a tu condicion cardiaca se aconseja mantener un ritmo moderado y poca exigencia fisica"
        elif intensidad_lesion == "C":
            mensaje_regla_2 = "Debido a tu condicion cardiaca se aconseja mantener un ritmo no muy exigente y una exigencia fisica moderada"
    if tipo_lesion == "A":
        if intensidad_lesion == "A":
            mensaje_regla_2 = "Debido a su lesion se aconseja evitar actividades que requieraran flexión profunda o trote."
        elif intensidad_lesion == "B":
            mensaje_regla_2 = "Debido a su lesion se aconseja evitar actividades que requieraran trote o carrera constante."
        elif intensidad_lesion == "C":
            mensaje_regla_2 = "Debido a su lesion se aconseja mantener un rimo moderado a la hora de correr."
    if tipo_lesion == "B":
        if intensidad_lesion == "A":
            mensaje_regla_2 = "Debido a su lesion se aconseja evitar actividades que requieraran esfuerso abdominal, movimientos lumbares o trote."
        elif intensidad_lesion == "B":
            mensaje_regla_2 = "Debido a su lesion se aconseja evitar actividades que requieraran cargar peso o movimientos lumbares pronunciados."
        elif intensidad_lesion == "C":
            mensaje_regla_2 = "Debido a su lesion se aconseja evitar actividades que requieran correr, trotar o saltar."
    if tipo_lesion == "C":
        if intensidad_lesion == "A":
            mensaje_regla_2 = "Debido a su lesion se aconseja evitar actividades que requieraran cargar mucho peso o movimientos de torsion."
        elif intensidad_lesion == "B":
            mensaje_regla_2 = "Debido a su lesion se aconseja evitar actividades que requieraran aplicar fuerza constante"
        elif intensidad_lesion == "C":
            mensaje_regla_2 = "Debido a su lesion se aconseja realizar un uso moderado de fuerza en el caso de realizar actividades que requieraran aplicar fuerza constante"
    
    if intensidad_lesion == "A":
        diccionario["yoga"]["puntaje"] += 3
        diccionario["natacion"]["puntaje"] += 1
    elif intensidad_lesion == "B":
        diccionario["waterpolo"]["puntaje"] += 3
        diccionario["yoga"]["puntaje"] += 1
    elif intensidad_lesion == "C":
        diccionario["natacion"]["puntaje"] += 3
        diccionario["waterpolo"]["puntaje"] += 1
    else:
        diccionario["rugby"]["puntaje"] += 2
        diccionario["futbol"]["puntaje"] += 2
        diccionario["rapel"]["puntaje"] += 1
        diccionario["tenis"]["puntaje"] += 1
    return mensaje_regla_2


#region REGLA 3

def regla_3(interes:str, tiempo_libre:int, intensidad:str):
    if interes == "A":
        if tiempo_libre < 3:
            if intensidad == "A":
                mensaje_regla_3 = "Se recomienda intencificar los entrenamientos si quieres ser competitivo"
            else:
                mensaje_regla_3 = "Vas Bien, segui entrenando asi."
        elif tiempo_libre < 6:
            if intensidad == "A":
                mensaje_regla_3 = "Se recomienda intencificar los entrenamientos si quieres ser competitivo"
            elif intensidad == "B":
                mensaje_regla_3 = "Vas Bien, segui entrenando asi."
            else:
                mensaje_regla_3 = "Vas Bien, no te esfuerces demaciado."
        else:
            if intensidad == "C":
                mensaje_regla_3 = "Te estas sobreesforzando, baja la intencidad"
            else:
                mensaje_regla_3 = " Vas Bien, segui entrenando asi."
            
    elif interes == "B" or interes == "C":
        if tiempo_libre < 3:
            if intensidad == "C":
                mensaje_regla_3 = "Te estas esforzando mucho para una actividad recreativa, baja la intencidad"
            else:
                mensaje_regla_3 = "Vas Bien, segui entrenando asi."
        elif tiempo_libre < 6:
            if intensidad == "C":
                mensaje_regla_3 = "Vas Bien, no te esfuerces demaciado"
            else:
                mensaje_regla_3 = "Vas Bien, segui entrenando asi."
        else:
            if intensidad == "C":
                mensaje_regla_3 = "Le estas dedicando mucho tiempo y esfuerzo, BAJA la intencidad"
            elif intensidad == "B":
                mensaje_regla_3 = "Le estas dedicando mucho tiempo y esfuerzo, puedes bajar un poco la intencidad"
            else:
                mensaje_regla_3 = " Vas Bien, segui entrenando asi. Pero dedica un poco menos de tiempo"
    else:
        if tiempo_libre < 3:
            if intensidad == "A":
                mensaje_regla_3 = "Se recomienda intencificar los entrenamientos si quieres recuperarte"
            else:
                mensaje_regla_3 = " Vas Bien, segui entrenando asi."
        elif tiempo_libre < 6:
            if intensidad == "A":
                mensaje_regla_3 = "Se recomienda intencificar los entrenamientos si quieres recuperarte"
            elif intensidad == "B":
                mensaje_regla_3 = "Vas Bien, segui entrenando asi."
            else:
                mensaje_regla_3 = "Vas Bien, no te esfuerces demaciado."
        else:
            if intensidad == "C" or intensidad == "B":
                mensaje_regla_3 = "Te estas sobreesforzando, baja la intencidad. Podrias empeorar tu condicion"
            else:
                mensaje_regla_3 = " Vas Bien, segui entrenando asi."
    return mensaje_regla_3


def regla_3_contadores_dic(diccionario, interes:str):
    if interes == "A":
        diccionario["rugby"]["puntaje"] += 3
        diccionario["rapel"]["puntaje"] += 2
        diccionario["boxeo"]["puntaje"] += 1
    elif interes == "B" or interes == "C":
        diccionario["futbol"]["puntaje"] += 3
        diccionario["tenis"]["puntaje"] += 2
        diccionario["ciclismo"]["puntaje"] += 1
    else:
        diccionario["waterpolo"]["puntaje"] += 3
        diccionario["natacion"]["puntaje"] += 2
        diccionario["yoga"]["puntaje"] += 1


def regla_3_mensaje(interes:str, tiempo_libre:int, intensidad:str):
    if interes == "A":
        if tiempo_libre < 3:
            if intensidad == "A":
                mensaje_regla_3 = "Se recomienda intencificar los entrenamientos si quieres ser competitivo"
            else:
                mensaje_regla_3 = "Vas Bien, segui entrenando asi."
        elif tiempo_libre < 6:
            if intensidad == "A":
                mensaje_regla_3 = "Se recomienda intencificar los entrenamientos si quieres ser competitivo"
            elif intensidad == "B":
                mensaje_regla_3 = "Vas Bien, segui entrenando asi."
            else:
                mensaje_regla_3 = "Vas Bien, no te esfuerces demaciado."
        else:
            if intensidad == "C":
                mensaje_regla_3 = "Te estas sobreesforzando, baja la intencidad"
            else:
                mensaje_regla_3 = " Vas Bien, segui entrenando asi."
    elif interes == "B" or interes == "C":
        if tiempo_libre < 3:
            if intensidad == "C":
                mensaje_regla_3 = "Te estas esforzando mucho para una actividad recreativa, baja la intencidad"
            else:
                mensaje_regla_3 = "Vas Bien, segui entrenando asi."
        elif tiempo_libre < 6:
            if intensidad == "C":
                mensaje_regla_3 = "Vas Bien, no te esfuerces demaciado"
            else:
                mensaje_regla_3 = "Vas Bien, segui entrenando asi."
        else:
            if intensidad == "C":
                mensaje_regla_3 = "Le estas dedicando mucho tiempo y esfuerzo, BAJA la intencidad"
            elif intensidad == "B":
                mensaje_regla_3 = "Le estas dedicando mucho tiempo y esfuerzo, puedes bajar un poco la intencidad"
            else:
                mensaje_regla_3 = " Vas Bien, segui entrenando asi. Pero dedica un poco menos de tiempo"
    else:
        if tiempo_libre < 3:
            if intensidad == "A":
                mensaje_regla_3 = "Se recomienda intencificar los entrenamientos si quieres recuperarte"
            else:
                mensaje_regla_3 = " Vas Bien, segui entrenando asi."
        elif tiempo_libre < 6:
            if intensidad == "A":
                mensaje_regla_3 = "Se recomienda intencificar los entrenamientos si quieres recuperarte"
            elif intensidad == "B":
                mensaje_regla_3 = "Vas Bien, segui entrenando asi."
            else:
                mensaje_regla_3 = "Vas Bien, no te esfuerces demaciado."
        else:
            if intensidad == "C" or intensidad == "B":
                mensaje_regla_3 = "Te estas sobreesforzando, baja la intencidad. Podrias empeorar tu condicion"
            else:
                mensaje_regla_3 = " Vas Bien, segui entrenando asi."
    return mensaje_regla_3


#region REGLA 4


def regla_4(intencidad_lesion, lesion, contacto, disposicion_equipo, intensidad) -> str:

    #Deportes para los contadores segun intencidad, gravedad de leciones y avercion al contacto(o desea de interactuar con un equipo)
    #Esta regla principalmente se enfoca a si son nesesarios los deportes de rehabilitación en caso de que el usuario tenga lesiones
    # o priorizar deportes de poca intencidad.

    deportes_social_intenzos = "Rugby; Boxeo; Baloncesto; Handball; Fútbol; Tenis; Ciclismo; Voleibol; Waterpolo; Hockey; Artes Marciales Mixtas"
    deportes_social_suave = "Softbol; Pádel; Ciclismo; Fútbol; Bochas; Tenis de Mesa; Boliche; Tejo; Voleibol (recreativo); Croquet"
    deportes_solitarios_intensos = "Escalada; Atletismo; Levantamiento de Pesas; Natación; Ciclismo de Montaña; Triatlón; Calistenia; Gimnasia"
    deportes_solitarios_suaves = "Golf; Tai Chi; Caminata; Tiro con Arco; Senderismo; Natación suave"
    deportes_recuperacion = "Yoga; Pilates; Caminata; Hidrogimnasia; Estiramiento (Stretching); Ciclismo estático suave; Tai Chi"

    deporte = "" #donde esta el "deporte =" seria donde van los incrementos (o decrementos si queres) a los contadores.

    if lesion == "S":
        if intencidad_lesion == "A":
            deporte = deportes_recuperacion
        elif intencidad_lesion == "B":
            if contacto == "A" or disposicion_equipo == "C" or disposicion_equipo == "D":
                deporte = deportes_solitarios_suaves
            else:
                deporte = deportes_social_suave
    else:
        if contacto == "A" or disposicion_equipo == "C" or disposicion_equipo == "D":
            if intensidad == "A":
                deporte = deportes_solitarios_intensos
            else:
                deporte = deportes_solitarios_suaves            
        else:
            if intensidad == "A" or intensidad == "B":
                deporte = deportes_social_intenzos
            else:
                deporte = deportes_social_suave

    return deporte  #esto esta retornando las cadenas de texto que estan arriba, supongo que deveria retornar un mensaje, pero no se que poner :p
                    #Supongo que podria ir algo que aclare si se le estan recomendndo deportes de rehabilitación o no

#region REGLA 5


def regla_5_v2(entorno:str, disposicion_equipo:str, interes:str):
    if entorno == "A":
        if disposicion_equipo == "D" or disposicion_equipo == "C":
            mensaje_regla_5 = "Adquiera equipo para uso personal y entre en casa lejos del estres social"
        elif disposicion_equipo == "B":
            if interes == "A" or interes == "D":
                mensaje_regla_5 = "Te recomendamos asistir a un gimnacio con un coach especializado"
            else:
                mensaje_regla_5 = "Te recomendamos alquilar una cancha con amigos y entrenar jugando con ellos"
        else:
            if interes == "A":
                mensaje_regla_5 = "Te recomendamos asistir a un club deportivo para ejercitarte de manera competitiva contra más personas"
            elif interes == "B" or interes == "C":
                mensaje_regla_5 = "Te recomendamos alquilar una cancha con amigos y entrenar jugando contra otros equipos"
            else:
                mensaje_regla_5 = "Te recomendamos asistir a Natatorio Avellaneda Olimpica a entrenar en las clases grupales de natacion"
    else:
        if disposicion_equipo == "D" or disposicion_equipo == "C":
            mensaje_regla_5 = "Trote suave de 4km con descanso de 10 minutos y vuelta a casa"
        elif disposicion_equipo == "B":
            if interes == "A":
                mensaje_regla_5 = "Te recomendamos ir a trotar a la reserva de la Costanera con amigos 8km con descansos de 10 minutos"
            elif interes == "D":
                mensaje_regla_5 = "Te recomendamos ir a trotar a la reserva de la Costanera con amigos 4km con descansos de 10 minutos"
            else:
                mensaje_regla_5 = "Te recomendamos hacer calistenia y circuitos en grupo en parques con estaciones de barras"
        else:
            if interes == "A":
                mensaje_regla_5 = "Te recomendamos anotarte a Bootcamp Urbano (clases militares adaptadas al mundo fitness)"
            else:
                mensaje_regla_5 = "Te recomendamos anotarte runfit en Estación Run Avellaneda"
    return mensaje_regla_5

def regla_5_contadores_dic(diccionario, entorno:str, disposicion_equipo: str, interes:str):
    if entorno == "A":
        if disposicion_equipo == "B":
            diccionario["tenis"]["puntaje"] += 3
            diccionario["yoga"]["puntaje"] += 3
            diccionario["boxeo"]["puntaje"] += 1
        elif disposicion_equipo == "A":
            if interes == "A" or interes == "D":
                diccionario["boxeo"]["puntaje"] += 3
                diccionario["natacion"]["puntaje"] += 3
                diccionario["rapel"]["puntaje"] += 1
                diccionario["yoga"]["puntaje"] += 1
            else:
                diccionario["tenis"]["puntaje"] += 3
                diccionario["yoga"]["puntaje"] += 1
                diccionario["natacion"]["puntaje"] += 1
        else:
            if interes == "A":
                diccionario["rugby"]["puntaje"] += 3
                diccionario["boxeo"]["puntaje"] += 1
            elif interes == "B" or interes == "C":
                diccionario["futbol"]["puntaje"] += 3
                diccionario["tenis"]["puntaje"] += 3
            else:
                diccionario["waterpolo"]["puntaje"] += 3
                diccionario["natacion"]["puntaje"] += 3
                diccionario["yoga"]["puntaje"] += 1
    else:
        if disposicion_equipo == "B":
            diccionario["tenis"]["puntaje"] += 1
            diccionario["ciclismo"]["puntaje"] += 3
        elif disposicion_equipo == "D" or disposicion_equipo == "C":
            if interes == "A":
                diccionario["rapel"]["puntaje"] += 3
                diccionario["rugby"]["puntaje"] += 1
            elif interes == "D":
                diccionario["natacion"]["puntaje"] += 3
                diccionario["waterpolo"]["puntaje"] += 1
            else:
                diccionario["tenis"]["puntaje"] += 3
                diccionario["futbol"]["puntaje"] += 1
        else:
            if interes == "A":
                diccionario["rugby"]["puntaje"] += 3
                diccionario["boxeo"]["puntaje"] += 1
            else:
                diccionario["futbol"]["puntaje"] += 3
                diccionario["waterpolo"]["puntaje"] += 3
                diccionario["natacion"]["puntaje"] += 1
                diccionario["tenis"]["puntaje"] += 1

#region REGLA 6

def obtener_mensaje_intensidad_a(tiempo_libre, lesiones):
    mensaje = ""
    if tiempo_libre >= 3 and tiempo_libre < 7:
        mensaje = "Te recomendamos ir a pilates de 1 a 3 horas semanales"
        if lesiones == "S":
            mensaje = "Te recomendamos ir a pilates de 1 a 3 horas semanales,con descansos 3 min por cada ejercicio"
    elif tiempo_libre >= 7 and tiempo_libre <= 24:
        mensaje = "Te recomendamos ir a yoga de 4 a 7 horas semanales"
        if lesiones == "S":
            mensaje = "Te recomendamos ir a yoga de 4 a 7 horas semanales, con descansos 5 min por cada ejercicio"
    elif tiempo_libre > 24 and tiempo_libre <= 84:
        mensaje = "Te recomendamos ir a caminata de 8 a 24 horas semanales"
        if lesiones == "S":
            mensaje = "Te recomendamos ir a caminata de 8 a 24 horas semanales, con descansos 10 min por cada ejercicio"
    elif tiempo_libre > 84:
        mensaje = "Te recomendamos ir a golf 25 a 84 horas semanales"
        if lesiones == "S":
            mensaje = "Te recomendamos ir a golf 25 a 84 horas semanales, con descansos 2 min por cada ejercicio"
    return mensaje


def obtener_mensaje_intensidad_b(tiempo_libre, lesiones):
    mensaje = ""
    if tiempo_libre >= 1 and tiempo_libre <= 3:
        mensaje = "Te recomendamos ir a ciclismo de 1 a 3 horas semanales"
        if lesiones == "S":
            mensaje = "Te recomendamos ir a ciclismo de 1 a 3 horas semanales, con descansos 15 min por cada ejercicio"
    elif tiempo_libre > 3 and tiempo_libre <= 7:
        mensaje = "Te recomendamos ir a natación de 4 a 7 horas semanales"
        if lesiones == "S":
            mensaje = "Te recomendamos ir a natación de 4 a 7 horas semanales, con descansos 20 min por cada ejercicio"
    elif tiempo_libre > 7 and tiempo_libre <= 24:
        mensaje = "Te recomendamos ir a tenis de 8 a 24 horas semanales"
        if lesiones == "S":
            mensaje = "Te recomendamos ir a tenis de 8 a 24 horas semanales, con descansos 30 min por cada ejercicio"
    elif tiempo_libre > 24:
        mensaje = "Te recomendamos ir a atletismo 25 a 84 horas semanales"
        if lesiones == "S":
            mensaje = "Te recomendamos ir a atletismo 25 a 84 horas semanales, con descansos 30 min por cada ejercicio"
    return mensaje


def obtener_mensaje_intensidad_c(tiempo_libre, lesiones):
    mensaje = ""
    if tiempo_libre >= 1 and tiempo_libre <= 3:
        mensaje = "Te recomendamos ir a boxeo de 1 a 3 horas semanales"
        if lesiones == "S":
            mensaje = "Te recomendamos ir a boxeo de 1 a 3 horas semanales, con descansos 30 min por cada ejercicio"
    elif tiempo_libre > 3 and tiempo_libre <= 7:
        mensaje = "Te recomendamos ir a baloncesto o hockey de 4 a 7 horas semanales"
        if lesiones == "S":
            mensaje = "Te recomendamos ir a baloncesto o hockey de 4 a 7 horas semanales, con descansos 20 min por cada ejercicio"
    elif tiempo_libre > 7 and tiempo_libre <= 24:
        mensaje = "Te recomendamos ir a futbol de 8 a 24 horas semanales"
        if lesiones == "S":
            mensaje = "Te recomendamos ir a futbol de 8 a 24 horas semanales, con descansos 25 min por cada ejercicio"
    elif tiempo_libre > 24:
        mensaje = "Te recomendamos ir a rugby 25 a 84 horas semanales"
        if lesiones == "S":
            mensaje = "Te recomendamos ir a rugby 25 a 84 horas semanales, con descansos 30 min por cada ejercicio"
    return mensaje


def regla_6(intensidad, tiempo_libre, lesiones):
    resultado = ""
    if intensidad == "A":
        resultado = obtener_mensaje_intensidad_a(tiempo_libre, lesiones)
    elif intensidad == "B":
        resultado = obtener_mensaje_intensidad_b(tiempo_libre, lesiones)
    elif intensidad == "C":
        resultado = obtener_mensaje_intensidad_c(tiempo_libre, lesiones)
    return resultado

#region REGLA 7



def regla_7_v2(entorno:str, presupuesto:str, interes:str):
    if entorno == "A":
        if presupuesto == "A":
            if interes == "A":
                mensaje_regla_7 = "Segun tu presupuesto y preferensias, una forma ideal de entrenar es usando Bandas elásticas (trabajar pecho, espalda, hombros, brazos y piernas) o barra de puerta ajustable "
            else:
                mensaje_regla_7 = "Segun tu presupuesto y preferensias podrias usar un kit de mancuernas regulables para iniciar a ejercitar!"
        elif presupuesto == "B":
            if interes == "A" or interes == "D":
                mensaje_regla_7 = "Segun tu presupuesto y preferensias podrias comprar una buena barra de dominadas para entrenar con todo!"
            else:
                mensaje_regla_7 = "Segun tu presupuesto y preferensias podrias comprar un buen kit de pesas y una colchoneta para iniciar a ejercitar!"
        else:
            if interes == "D" or interes =="C":
                mensaje_regla_7 = "Segun tu presupuesto y preferensias podrias comprar una buena cinta caminadora para entrenar!"
            elif interes == "A":
                mensaje_regla_7 = "Segun tu presupuesto y preferensias podrias comprar una maquina multigimnasio para entrenar con todo!!!"
            else:
                mensaje_regla_7 = "Segun tu presupuesto y preferensias podrias comprar el nuevo juego y equipo de Zwift, para entrenar y divertirte con amigos"
    else:
        if presupuesto == "A":
            if interes == "A":
                mensaje_regla_7 = "Segun tu presupuesto y preferensias podrias ir a entrenar a un club del barrio para iniciar sin gastar mucho"
            else:
                mensaje_regla_7 = "Segun tu presupuesto y preferensias podrias usar las maquinas disponibles en parques de capital para entrenar en el ambiente"
        elif presupuesto == "B":
            if interes == "A" or interes == "D":
                mensaje_regla_7 = "Segun tu presupuesto y preferensias podrias aprevechar e ir a un buen gimanasio como por ejemplo Megatlon"
            else:
                mensaje_regla_7 = "Segun tu presupuesto y preferensias podrias anotarte a sesiones de entrenamiento fitnes grupal en los parques de tu barrio (ej: La costanera, Parque Lezema)"     
        else:
            if interes == "A":
                mensaje_regla_7 = "Segun tu presupuesto y preferensias podrias comprar un trineo de potencia y arrastre para entrenar con todo fuera de tu casa"
            else:
                mensaje_regla_7 = "Segun tu presupuesto y preferensias podrias comprar una bicicleta para entrenarte lejos de tu casa"
    return mensaje_regla_7


def regla_7_contadores_dic(diccionario, entorno:str, presupuesto:str, interes:str):
    if entorno == "A":
        if presupuesto == "A":
            if interes == "A":
                diccionario["boxeo"]["puntaje"] += 3
                diccionario["rapel"]["puntaje"] += 1
            else:
                diccionario["tenis"]["puntaje"] += 3
                diccionario["yoga"]["puntaje"] += 3
                diccionario["natacion"]["puntaje"] += 1
        elif presupuesto == "B":
            if interes == "A" or interes == "D":
                diccionario["rugby"]["puntaje"] += 3
                diccionario["waterpolo"]["puntaje"] += 3
                diccionario["natacion"]["puntaje"] += 1
                diccionario["boxeo"]["puntaje"] += 1
            else:
                diccionario["tenis"]["puntaje"] += 3
                diccionario["futbol"]["puntaje"] += 1
        else:
            if interes == "D" or interes =="C":
                diccionario["tenis"]["puntaje"] += 3
                diccionario["yoga"]["puntaje"] += 3
                diccionario["natacion"]["puntaje"] += 1
            elif interes == "A":
                diccionario["boxeo"]["puntaje"] += 3
                diccionario["rugby"]["puntaje"] += 1
            else:
                diccionario["tenis"]["puntaje"] += 3
                diccionario["yoga"]["puntaje"] += 1
    else:
        if presupuesto == "A":
            if interes == "A":
                diccionario["rugby"]["puntaje"] += 3
                diccionario["boxeo"]["puntaje"] += 1
            else:
                diccionario["futbol"]["puntaje"] += 3
                diccionario["ciclismo"]["puntaje"] += 3
                diccionario["natacion"]["puntaje"] += 1
        elif presupuesto == "B":
            if interes == "A" or interes == "D":
                diccionario["rapel"]["puntaje"] += 3
                diccionario["ciclismo"]["puntaje"] += 3
                diccionario["natacion"]["puntaje"] += 1
            else:
                diccionario["futbol"]["puntaje"] += 3
                diccionario["tenis"]["puntaje"] += 1       
        else:
            if interes == "A":
                diccionario["rugby"]["puntaje"] += 3
                diccionario["rapel"]["puntaje"] += 1
            else:
                diccionario["futbol"]["puntaje"] += 3
                diccionario["waterpolo"]["puntaje"] += 3
                diccionario["natacion"]["puntaje"] += 1
                diccionario["tenis"]["puntaje"] += 1

#region REGLA 8

def regla_8_dic(tiempo_libre:int, interes:str, entorno: str, diccionario):
    if tiempo_libre < 3: # POCO TIEMPO LIBRE
        if interes == "A":
            diccionario["tenis"]["rugby"] += 2
            if entorno == "A":
                mensaje_regla_8 = "Poco tiempo: Dedica tus horas exclusivamente a tu deporte principal en interior para mantener tu nivel competitivo."
                diccionario["boxeo"]["puntaje"] += 3
            else:
                mensaje_regla_8 = "Poco tiempo: Enfócate al 100 en tu deporte principal al aire libre para no perder competitividad."
                diccionario["rapel"]["puntaje"] += 3
        elif interes == "B" or interes == "C":
            diccionario["futbol"]["puntaje"] += 2
            if entorno == "A":
                mensaje_regla_8 = "Poco tiempo: Organiza 1 o 2 sesiones breves en interior junto a tus compañeros para despejarte."
                diccionario["tenis"]["puntaje"] += 3
            else:
                mensaje_regla_8 = "Poco tiempo: Realiza 1 salida semanal al aire libre, dándole prioridad a disfrutar el pasatiempo con amigos."
                diccionario["ciclismo"]["puntaje"] += 3
        else:
            diccionario["waterpolo"]["puntaje"] += 2
            if entorno == "A":
                mensaje_regla_8 = "Poco tiempo: Haz sesiones intensas de acondicionamiento en interior para aprovechar al máximo las pocas horas disponibles."
                diccionario["yoga"]["puntaje"] += 3
            else:
                mensaje_regla_8 = "Poco tiempo: Aprovecha para realizar rutinas de calistenia o trotes cortos y exigentes al aire libre."
                diccionario["natacion"]["puntaje"] += 3
    elif tiempo_libre <= 6: #TIEMPO LIBRE MEDIO
            if interes == "A":
                diccionario["rugby"]["puntaje"] += 2
                if entorno == "A":
                    mensaje_regla_8 = "Tiempo moderado: Alterna 2 días de práctica técnica de tu deporte en interior y 1 día de entrenamiento físico."
                    diccionario["boxeo"]["puntaje"] += 3
                else:
                    mensaje_regla_8 = "Tiempo moderado: Intercala 2 días de deporte competitivo al aire libre con 1 día de táctica o descanso activo."
                    diccionario["rapel"]["puntaje"] += 3
            elif interes == "B" or interes == "C":
                diccionario["futbol"]["puntaje"] += 2
                if entorno == "A":
                    mensaje_regla_8 = "Tiempo moderado: Rota entre 1 día de clase grupal de interior y 1 día de práctica libre para socializar y jugar."
                    diccionario["tenis"]["puntaje"] += 3
                else:
                    mensaje_regla_8 = "Tiempo moderado: Alterna 1 día de deporte en equipo al aire libre y 1 día de actividad netamente recreativa."
                    diccionario["ciclismo"]["puntaje"] += 3
            else:
                diccionario["waterpolo"]["puntaje"] += 2
                if entorno == "A":
                    mensaje_regla_8 = "Tiempo moderado: Varía entre 2 disciplinas de interior enfocadas en el desarrollo físico (ej. fuerza un día, resistencia aeróbica otro)."
                    diccionario["yoga"]["puntaje"] += 3
                else:
                    mensaje_regla_8 = "Tiempo moderado: Intercala rutinas de fuerza al aire libre con días de resistencia constante como trotes medianos."
                    diccionario["natacion"]["puntaje"] += 3
    else: # MUCHO TIEMPO LIBRE
        if interes == "A":
            diccionario["rugby"]["puntaje"] += 2
            if entorno == "A":
                mensaje_regla_8 = "Mucho tiempo: Plan rotativo estructurado. 3 días de deporte principal en interior, 1 día de fuerza pura, y 1 día de táctica."
                diccionario["boxeo"]["puntaje"] += 3
            else:
                mensaje_regla_8 = "Mucho tiempo: Plan rotativo estructurado. 3 días de deporte competitivo al aire libre alternando con 2 días de acondicionamiento general."
                diccionario["rapel"]["puntaje"] += 3
        elif interes == "B" or interes == "C":
            diccionario["futbol"]["puntaje"] += 2
            if entorno == "A":
                mensaje_regla_8 = "Mucho tiempo: Explora toda la lista. Rota entre 3 deportes distintos de interior durante la semana para evitar la monotonía."
                diccionario["tenis"]["puntaje"] += 3
            else:
                mensaje_regla_8 = "Mucho tiempo: Variedad total. Dedica 2 días a deportes de equipo al aire libre y otros 2 a actividades sociales relajadas."
                diccionario["ciclismo"]["puntaje"] += 3
        else:
            diccionario["waterpolo"]["puntaje"] += 2
            if entorno == "A":
                mensaje_regla_8 = "Mucho tiempo: Combina 2 días de resistencia aeróbica en interior con 2 días de fuerza, siempre en días alternos para recuperación."
                diccionario["yoga"]["puntaje"] += 3
            else:
                mensaje_regla_8 = "Mucho tiempo: Rota las disciplinas. Alterna caminata constante, trote rapido y ejercicios de fuerza al aire libre distribuidos en 4 o 5 días."
                diccionario["natacion"]["puntaje"] += 3
    return mensaje_regla_8

#region REGLA 9

def regla_9_lesiones_dic(disposicion_equipo:str, interes:str, diccionario): 
        if disposicion_equipo == "D" or disposicion_equipo == "C":
            mensaje_regla_9 = "Entrenar en solitario esta bien, pero necesitaras un coach para tu recuperacion"
            diccionario["ciclismo"]["puntaje"] += 3
            diccionario["yoga"]["puntaje"] += 3
            diccionario["boxeo"]["puntaje"] += 1   
        elif disposicion_equipo == "B":
            if interes == "B" or interes == "D":
                mensaje_regla_9 = "Recomendamos entrenar junto a otros compañeros que te ayuden a llevar tu recuperacion"
                diccionario["tenis"]["puntaje"] += 3
                diccionario["futbol"]["puntaje"] += 1
            elif interes == "C":
                mensaje_regla_9 = "Recomendamos entrenar junto a amigos que te ayuden a llevar tu recuperacion"
                diccionario["futbol"]["puntaje"] += 3
                diccionario["natacion"]["puntaje"] += 1
            else:
                mensaje_regla_9 = "Recomendamos buenos entrenamientos junto a couchs profesionales"
                diccionario["rapel"]["puntaje"] += 3
                diccionario["rugby"]["puntaje"] += 1
        else:
            if interes == "B" or interes == "D":
                mensaje_regla_9 = "Recomendamos entrenar junto a otros compañeros que te ayuden a llevar tu recuperacion, pero que la gente no te distraiga!"
                diccionario["waterpolo"]["puntaje"] += 3
                diccionario["futbol"]["puntaje"] += 1
            elif interes == "C":
                mensaje_regla_9 = "Recomendamos entrenar junto a amigos que te ayuden a llevar tu recuperacion"
                diccionario["waterpolo"]["puntaje"] += 3
                diccionario["yoga"]["puntaje"] += 1
            else:
                mensaje_regla_9 = "Recomendamos buenos entrenamientos en grupo junto a un couchs profesionales, pero que no te distraigas"
                diccionario["rugby"]["puntaje"] += 3
                diccionario["waterpolo"]["puntaje"] += 1
        return mensaje_regla_9

def regla_9_no_lesiones_dic(disposicion_equipo:str, interes:str, diccionario): 
        if disposicion_equipo == "D" or disposicion_equipo == "C":
            if interes == "A"or interes == "D":
                mensaje_regla_9 = "Recomendamos entrenar solo, pero a veces un profesional podria ayudarte a mejorar mas"
                diccionario["yoga"]["puntaje"] += 3
                diccionario["boxeo"]["puntaje"] += 3
                diccionario["natacion"]["puntaje"] += 1
            else:
                mensaje_regla_9 = "podes continuar entrenando en solitario"
                diccionario["ciclismo"]["puntaje"] += 3
                diccionario["tenis"]["puntaje"] += 3
                diccionario["natacion"]["puntaje"] += 1
        elif disposicion_equipo == "B":
            if interes == "A":
                mensaje_regla_9 = "Recomendamos entrenar junto a un profesional para ayudarte en tu mejoras"
                diccionario["boxeo"]["puntaje"] += 3
                diccionario["rugby"]["puntaje"] += 1
            elif interes == "D":
                mensaje_regla_9 = "Recomendamos entrenar junto a un profesional para mejorar tu fisico"
                diccionario["natacion"]["puntaje"] += 3
                diccionario["yoga"]["puntaje"] += 1
            else:
                mensaje_regla_9 = "Recomendamos un buen entrenamiento en grupo"
                diccionario["tenis"]["puntaje"] += 3
                diccionario["futbol"]["puntaje"] += 1
        else:
            if interes == "A" or interes == "D":
                mensaje_regla_9 = "Recomendamos entrenar junto un grupo profesional, pero no te desconcentres de tu objetivo"
                diccionario["boxeo"]["puntaje"] += 3
                diccionario["waterpolo"]["puntaje"] += 1
                diccionario["rugby"]["puntaje"] += 1
            else:
                mensaje_regla_9 = "Recomendamos un buen entrenamiento en grupo y amigos"
                diccionario["futbol"]["puntaje"] += 3
                diccionario["tenis"]["puntaje"] += 3
        return mensaje_regla_9

#region PUNTAJE/GRAFICO

def calcular_puntaje_final_dic(diccionario):
    nombres_deportes = list(diccionario.keys())
    puntajes = [datos["puntaje"] for datos in diccionario.values()]
    mayor_puntaje = 0
    lista_deportes_recomendados = []
    for i in range(0, len(puntajes), 1):
        if puntajes[i] > mayor_puntaje:
            mayor_puntaje = puntajes[i]

    for i in range(0, len(puntajes), 1):
        if puntajes[i] == mayor_puntaje:
            lista_deportes_recomendados.append(nombres_deportes[i].upper())

    if len(lista_deportes_recomendados) == 1:
        print(f"FELICIDADES!!! Tu deporte ideal es *redoble de tambores* {lista_deportes_recomendados[0]}!!!!")
    else:
        x = " - ".join(lista_deportes_recomendados)
        print(f"FELICIDADES!!! Tus deportes ideales son *redoble de tambores* {x}!!!!")
    return lista_deportes_recomendados

def grafico_dic(diccionario):
    nombres_deportes = list(diccionario.keys())
    puntajes = [datos["puntaje"] for datos in diccionario.values()]
    print("--- CLASIFICACIÓN DE PUNTOS ---")
    for i in range(len(nombres_deportes)):
        nombre = nombres_deportes[i]
        punto = puntajes[i]        
        print(f"{nombre:10} | {'█' * punto} ({punto})")

#region Archivo

def crear_guardar_csv(lista: list[dict], iteracion): #path : str
    path = f"Usuaruio_{iteracion}.csv"
    with open(path, "w", encoding= "utf-8") as archivo:
        for juego in lista:
            registro = f"{juego["id"]:5}{juego["nombre"]:20}{juego["consola"]:10}{juego["precio"]:10}"
            archivo.write(registro)

def guardar_respuestas_json(respuestas: dict, path: str) -> None:
    with open(path, "w", encoding="utf-8") as archivo:
        json.dump(respuestas, archivo, ensure_ascii=False, indent=4)

def guardar_respuestas_json_local(respuestas: dict) -> None:
    nombre = respuestas["nombre_usuario"]
    path = f"Usuario_{nombre}.json"

    with open(path, "w", encoding="utf-8") as archivo:
        json.dump(respuestas, archivo, ensure_ascii=False, indent=4)

def cargar_respuestas_json(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as archivo:
        return json.load(archivo)

def recolectar_respuestas(nombre_usuario) -> dict:
    nombre = nombre_usuario
    interes = cuestionario_interes()
    contacto = cuestionario_contacto()
    disposicion_equipo = cuestionario_disposicion_equipo()
    tiempo_libre = cuestionario_tiempo_libre()
    presupuesto = cuestionario_presupuesto()
    intensidad = cuestionario_intensidad()
    entorno = cuestionario_entorno()
    lesion = cuestionario_lesion()
    tipo_lesion = cuestionario_tipo_lesion(lesion)
    intensidad_lesion = cuestionario_intensidad_lesion(lesion)
    altura = ingresar_altura()
    peso = ingresar_peso()
    edad = ingresar_edad()

    respuestas = {
        "nombre_usuario": nombre,
        "interes": interes,
        "contacto": contacto,
        "disposicion_equipo": disposicion_equipo,
        "tiempo_libre": tiempo_libre,
        "presupuesto": presupuesto,
        "intensidad": intensidad,
        "entorno": entorno,
        "lesion": lesion,
        "tipo_lesion": tipo_lesion,
        "intensidad_lesion": intensidad_lesion,
        "altura": altura,
        "peso": peso,
        "edad": edad,
    }
    return respuestas

def recolectar_respuestas_post_cuestionario(nombre_usuario, usuario_interes, usuario_contacto, usuario_disposicion_equipo, usuario_tiempo_libre, usuario_presupuesto, usuario_intensidad, usuario_entorno, usuario_lesion, usuario_tipo_lesion, usuario_intensidad_lesion, usuario_altura, usuario_peso, usuario_edad) -> dict:
    nombre = nombre_usuario
    interes = usuario_interes
    contacto = usuario_contacto
    disposicion_equipo = usuario_disposicion_equipo
    tiempo_libre = usuario_tiempo_libre
    presupuesto = usuario_presupuesto
    intensidad = usuario_intensidad
    entorno = usuario_entorno
    lesion = usuario_lesion
    tipo_lesion = usuario_tipo_lesion
    intensidad_lesion = usuario_intensidad_lesion
    altura = usuario_altura
    peso = usuario_peso
    edad = usuario_edad
    
    respuestas = {
        "nombre_usuario": nombre,
        "interes": interes,
        "contacto": contacto,
        "disposicion_equipo": disposicion_equipo,
        "tiempo_libre": tiempo_libre,
        "presupuesto": presupuesto,
        "intensidad": intensidad,
        "entorno": entorno,
        "lesion": lesion,
        "tipo_lesion": tipo_lesion,
        "intensidad_lesion": intensidad_lesion,
        "altura": altura,
        "peso": peso,
        "edad": edad,
    }
    
    return respuestas


def cargar_usuario_json(path: str) -> dict:
    """Carga los datos de un usuario guardado desde un archivo JSON.

    Args:
        path (str): Ruta o nombre del archivo JSON del usuario.

    Returns:
        dict: Diccionario con los datos del usuario cargados desde el archivo.
    """
    with open(path, "r", encoding="utf-8") as archivo:
        usuario = json.load(archivo)
    return usuario