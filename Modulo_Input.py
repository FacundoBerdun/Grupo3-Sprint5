from Modulo_Reglas import convertidor_mayusculas

def cuestionario_interes() -> str:
    """Pregunta al usuario cual es su interes principal

    Returns:
        str: retorna un string monosilábico en representacion de la eleccion del usuario 
    """
    print("Cual es tu interes en el deporte? (Responda: A / B / C / D)")
    interes = input("Interes: A. Competitivo ; B. Socializacion ; C. Pasatiempo ; D. Mejorar Condición Física o Recuperacion: ")
    interes =convertidor_mayusculas(interes)
    while interes != "A" and interes != "B" and interes != "C" and interes != "D":
        print("ERROR... Responda: A ; B ; C o D")
        interes = input("Interes: A. Competitivo ; B. Socializacion ; C. Pasatiempo ; D. Mejorar Condición Física o Recuperacion: ")
        interes =convertidor_mayusculas(interes)    
    return interes

def cuestionario_contacto() -> str:
    """Pregunta al usuario si tiene abersion o desagrado al contacto con otras personas

    Returns:
        str: retorna un string monosilábico en representacion de la eleccion del usuario 
    """
    print("¿Siente aversion o desagrado al contacto con otras personas? (Responda: A / B / C )")
    contacto = input("Aversion al Contacto: A. Intenso ; B. Leve ; C. Nulo: ")
    contacto =convertidor_mayusculas(contacto)
    while contacto != "A" and contacto != "B" and contacto != "C":
        print("ERROR... Responda: A ; B o C")
        contacto = input("Aversio al Contacto: A. Intenso ; B. Leve ; C. Nulo (Responda: A / B / C ): ")
        contacto =convertidor_mayusculas(contacto)
    return contacto

def cuestionario_disposicion_equipo() -> str:
    """Pregunta al usuario que tan dispuesto esta a participar en un equipo

    Returns:
        str: retorna un string monosilábico en representacion de la eleccion del usuario 
    """
    print("¿Esta dispuesto a colaborar e interactuar con un equipo? (Responda: A / B / C / D )")
    disposicion_equipo = input("Disposicion a equipos: A. Preferentemente Si ; B. Dispuesto ; C. Indiferente ; D. Preferentemente No: ")
    disposicion_equipo =convertidor_mayusculas(disposicion_equipo)
    while disposicion_equipo != "A" and disposicion_equipo != "B" and disposicion_equipo != "C" and disposicion_equipo != "D":
        print("ERROR... Responda: A ; B o C")
        disposicion_equipo = input("Disposicion a equipos: A. Preferentemente Si ; B. Dispuesto ; C. Indiferente : D. Preferentemente No (Responda: A / B / C / D ): ")
        disposicion_equipo =convertidor_mayusculas(disposicion_equipo)
    return disposicion_equipo

def cuestionario_tiempo_libre()-> int:
    """Pregunta al usuario cuanto tiempo libre dispone a la semana

    Returns:
        int: retorna un entero 
    """
    print("¿Cuantas horas de tiempo libre dispone a la semana? (Hrs)")
    tiempo_libre = float(input("Ingrese tiempo libre a la semana: "))
    while tiempo_libre < 1 or tiempo_libre > 84:
        print("ERROR... ingrese un valor entre 1 y 84.")
        tiempo_libre = float(input("Ingrese tiempo libre a la semana en horas: "))
    return tiempo_libre

def cuestionario_presupuesto() -> str:
    """Pregunta al usuario su presupuesto aproximado

    Returns:
        str: retorna un string monosilábico en representacion de la eleccion del usuario 
    """
    print("¿De que presupuesto dispone? (Responda: A / B / C )")
    presupuesto = input("Presupuesto: A. +$50000  ; B. +$150000 ; C. +$300000: ")
    presupuesto =convertidor_mayusculas(presupuesto)
    while presupuesto != "A" and presupuesto != "B" and presupuesto != "C":
        print("ERROR... Responda: A ; B o C")
        presupuesto = input("Presupuesto: A. +$50000  ; B. +$150000 ; C. +$300000: ")
        presupuesto =convertidor_mayusculas(presupuesto)
    return presupuesto

def cuestionario_intensidad() -> str:
    """Pregunta al usuario que tan intenso desea que sean los deportes

    Returns:
        str: retorna un string monosilábico en representacion de la eleccion del usuario 
    """
    print("¿Con que nivel de intencidad realiza sus entrenamientos? (Responda: A / B / C )")
    intensidad = input("Intensidad: A. Tranquilo  ; B. Equilibrado ; C. Intenzo: ")
    intensidad =convertidor_mayusculas(intensidad)
    while intensidad != "A" and intensidad != "B" and intensidad != "C":
        print("ERROR... Responda: A ; B o C")
        intensidad = input("Intensidad: A. Tranquilo  ; B. Equilibrado ; C. Intenzo: ")
        intensidad =convertidor_mayusculas(intensidad)
    return intensidad

def cuestionario_entorno() -> str:
    """Pregunta al usuario si prefiere los entornos techados o al aire libre

    Returns:
        str: retorna un string monosilábico en representacion de la eleccion del usuario
        (Prodria modificarse para que rotorne un booleano)
    """
    print("¿Con que entorno se siente mas comodo? (Responda: A / B)")
    entorno = input("Entorno: A. Interior  ; B. Exterior: ")
    entorno =convertidor_mayusculas(entorno)
    while entorno != "A" and entorno != "B":
        print("ERROR... Responda: A / B")
        entorno = input("Entorno: A. Interior  ; B. Exterior: ")
        entorno =convertidor_mayusculas(entorno)
    return entorno

def cuestionario_lesion() -> str:
    """Pregunta al usuario si tiene lesiones o unacondicion fisica adversa

    Returns:
        str: retorna un string monosilábico en representacion de la eleccion del usuario
        (Prodria modificarse para que rotorne un booleano)
    """
    lesion = input("¿Tenés alguna lesión? S/N: ")
    lesion =convertidor_mayusculas(lesion)
    while lesion != "S" and lesion != "N":
        lesion = input("ERROR responda S/N: ")
        lesion =convertidor_mayusculas(lesion)
    return lesion

def cuestionario_tipo_lesion(lesion: str) -> str:
    """En caso de que el usuario tenga lesiones, pregunta al usuario que tipo de lesion o condicion es

    Returns:
        str: retorna un string monosilábico en representacion de la eleccion del usuario
    """
    if lesion == "S":
        tipo_lesion = input("Selecciones su tipo de lesion: A. Pierna/Rodilla ; B. Cintura/Lumbar ; C. Brazo/Mano ; D. Enfermedad Cardiaca: ")
        tipo_lesion =convertidor_mayusculas(tipo_lesion)
        while tipo_lesion != "A" and tipo_lesion != "B" and tipo_lesion != "C" and tipo_lesion != "D":
            print("ERROR...")
            tipo_lesion = input("Opciones: A. Pierna/Rodilla ; B. Cintura/Lumbar ; C. Brazo/Mano ; D. Enfermedad Cardiaca: ")
            tipo_lesion =convertidor_mayusculas(tipo_lesion)
    if lesion == "N":
        tipo_lesion = None
    return tipo_lesion

def cuestionario_intensidad_lesion(lesion: str) -> str:
    """En caso de que el usuario tenga lesiones, pregunta al usuario que tan grave es la lesion

    Returns:
        str: retorna un string monosilábico en representacion de la eleccion del usuario
    """
    if lesion == "S":
        intensidad_lesion = input("Seleccione intensidad de lesion: A. Fuerte ; B. Moderada ; C. Leve: ")
        intensidad_lesion =convertidor_mayusculas(intensidad_lesion)
        while intensidad_lesion != "A" and intensidad_lesion != "B" and intensidad_lesion != "C":
            intensidad_lesion = input("ERROR opciones: A. Fuerte ; B. Moderada ; C. Leve (Responda: A / B / C ): ")
            intensidad_lesion =convertidor_mayusculas(intensidad_lesion)
    if lesion == "N":
        intensidad_lesion = None
    return intensidad_lesion

def ingresar_altura() -> int:
    """Pregunta al usuario su altura

    Returns:
        int: retorna un entero 
    """
    altura = int(input("Ingrese su altura (cm): "))
    while altura < 100 or altura > 300:
        print("ERROR solo valores entre 100 y 300")
        altura = int(input("Ingrese su altura: "))
    return altura

def ingresar_peso() -> int:
    """Pregunta al usuario csu peso

    Returns:
        int: retorna un entero 
    """
    peso = int(input("Ingrese su peso (kg): "))
    while peso < 30 or peso > 300:
        peso = int(input("Ingrese su peso: "))
        print("ERROR solo valores entre 30 y 300")
    return peso

def ingresar_edad() -> int:
    """Pregunta al usuario su edad

    Returns:
        int: retorna un entero 
    """
    edad = int(input("Ingrese su edad: "))
    while edad < 18 or edad > 120:
        print("ERROR solo valores entre 18 y 120")
        edad = int(input("Ingrese su edad: "))
    return edad