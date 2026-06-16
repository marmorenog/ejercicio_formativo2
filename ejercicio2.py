def mostrar_menu():
    print("\n===MENÚ PRINCIPAL===")
    print("1.Registrar reserva")
    print("2.Buscar reserva")
    print("3.Eliminar Reserva")
    print("4.Actualizar confirmaciones")
    print("5.Mostrar reservas")
    print("6.Salir")

def leer_opcion():
    while True:
        try:
            opcion=int(input("Seleccione una opción: "))
            if opcion>=1 and opcion<=6:
                return opcion
            print("Error!! Debe ingresar opción entre 1 y 6")
        except:
            print("Error! Debe ingresar un número")

def validar_codigo_reserva(codigo_reserva):
    if  len(codigo_reserva)!=7:
        return False
    if " " in codigo_reserva:
        return False
    if codigo_reserva[0].upper() != "R":
        return False
    return True
    
def validar_nombre_solicitante(nombre):
    if len(nombre)<5:
        return False
    for caracter in nombre:
        if caracter.isdigit():
            return False
    return True

def validar_tipo_sala(valor):
    if valor.upper() =="P" or valor.upper() == "M" or valor.upper()=="G":
        return True 
    return False

def validar_cantidad_personas(cantidad):
    try:
        cantidad= int(cantidad)
        if cantidad>=2 and cantidad<=20:
            return True
        return False
    except:
        return False

def validar_horas_reserva(horas):
    try:
        horas=int(horas)
        if horas>=1 and horas<=8:
            return True
        return False
    except:
        return False

def buscar_registro(lista,codigo_reserva):
    for posicion in range(len(lista)):
        if lista[posicion]["codigo_reserva"] == codigo_reserva:
            return posicion
    return -1

def agregar_reservas(codigo):
    #Solicitar código
    while True:
        codigo_reserva=input("Ingresar código de reserva(R): ").upper()
        if not validar_codigo_reserva(codigo_reserva):
            print("Error! Código Inválido")
            continue
        if buscar_registro(reservas,codigo_reserva)!=-1:
            print("Error! Ya existe código")
            continue
        break
    while True:
        nombre_solicitante= input("Ingrese nombre del solicitante: ")
        if validar_nombre_solicitante(nombre_solicitante):
            break
        print("Error! Nombre inválido")
    
    while True:
        tipo_sala=input("Ingrese tipo de sala (P/M/G): ")
        if validar_tipo_sala(tipo_sala):
            tipo_sala=tipo_sala.upper()
            break
        print("Error! Sala inválida")
    
    while True:
        cantidad_persona=input("Ingrese cantidad de personas: ")
        if validar_cantidad_personas(cantidad_persona):
            cantidad_persona=int(cantidad_persona)
            break
        print("Error! Cantidada inválida")

    while True: 
        horas_reserva= input("Ingrese hora de la reserva: ")
        if validar_horas_reserva(horas_reserva):
            horas = int (horas_reserva)
            break
        print("Error! Hora inválida")
    
    reserva = {
        "codigo_reserva": codigo_reserva,
        "nombre_solicitante" : nombre_solicitante,
        "tipo_sala" : tipo_sala,
        "cantidad_personas" : cantidad_persona,
        "horas_reserva": horas_reserva,
        "confirmada" : False

    }
    reservas.append(reserva)
    print("Solicitud de reserva agregada correctamente")

def eliminar_reservas(reservas,codigo_reserva):
    posicion=buscar_registro(reservas,codigo_reserva)
    if posicion== -1:
        print("Reserva no encontrada")
    else:
        reservas.pop(posicion)
        print("Reserva eliminada")

        
def actualizar_reserva(reservas):
    for reserva in reservas:
        if reserva["cantidad_personas"]>=10:
            reserva["confirmada"] = True
        else:
            reserva["confirmada"] = False
    print("Estado de la reserva actulizado")

def mostrar_reservas(reservas):
    if len(reservas) == 0:
        print("No existen reservas registradas")
        return
    for reserva in reservas:
        print("\n--------------")
        print("Codigo de reserva: ",reserva["codigo_reserva"])
        print("Nombre solicitante: ",reserva["nombre_solicitante"])
        print("Tipo de sala: ",reserva["tipo_sala"])
        print("Cantidad de personas: ",reserva["cantidad_personas"])
        print("Hora de reserva: ",reserva["horas_reserva"])
        print("Estado de reserva: ",reserva["confirmada"])



reservas=[]

while True:
    print("Programa iniciado")
    mostrar_menu()
    opcion=leer_opcion()
    if opcion==1:
        agregar_reservas(reservas)
    elif opcion==2:
        codigo_reserva=input("Ingrese código de reserva: ")
        posicion = buscar_registro(reservas,codigo_reserva)
        if posicion ==-1:
            print("Reserva no encontrada")
        else:
            print("Reserva encontrada en la posición",posicion)
    elif opcion==3:
        codigo_reserva = input("Ingrese reserva a eliminar: ")
        eliminar_reservas(reservas,codigo_reserva)
    elif opcion==4:
        actualizar_reserva(reservas)
    elif opcion==5:
        mostrar_reservas(reservas)
    elif opcion==6:
        print("Programa finalizado")
        break
