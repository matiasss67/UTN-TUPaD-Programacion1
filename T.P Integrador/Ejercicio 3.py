#3-) "Agenda de turnos con Nombres"
lunes1 = "libre"
lunes2 = "libre"
lunes3 = "libre"
lunes4 = "libre"
cant_turnoslunes = 0

martes1 = "libre"
martes2 = "libre"
martes3 = "libre"
cant_turnosmartes = 0

nombre_operador = input ("Introduzca su nombre: ")
while nombre_operador.isalpha () == False:
    nombre_operador = input ("Error, solo se permiten letras: ")
while nombre_operador.isalpha () == True:
    print ("1. Reservar turno")
    print ("2. Cancelar turno")
    print ("3. Ver agenda del dia")
    print ("4. Ver resumen general")
    print ("5. Cerrar sistema")
    opcion_turnos = input ("")
    if opcion_turnos.isdigit () == False:
        print ("Introduzca un número válido")
        continue
    opcion_turnos = int (opcion_turnos)
    if opcion_turnos > 5 or opcion_turnos <1:
        print ("Opción fuera de rango")
        continue
    if opcion_turnos == 1:
        dia = input("Día (1=Lunes, 2=Martes): ")
        if not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error: día inválido.")
            continue

        nombre_paciente = input("Nombre del paciente: ")
        while not nombre_paciente.isalpha():
            nombre_paciente = input("Error. Solo letras: ")
        if dia == "1":
            if (nombre_paciente.lower() == lunes1 or nombre_paciente.lower() == lunes2 or 
                nombre_paciente.lower() == lunes3 or nombre_paciente.lower() == lunes4):
                print("Error: paciente ya tiene turno ese día.")
            elif lunes1 == "libre":
                lunes1 = nombre_paciente.lower()
                cant_turnoslunes += 1
            elif lunes2 == "libre":
                lunes2 = nombre_paciente.lower()
                cant_turnoslunes += 1
            elif lunes3 == "libre":
                lunes3 = nombre_paciente.lower()
                cant_turnoslunes += 1
            elif lunes4 == "libre":
                lunes4 = nombre_paciente.lower()
                cant_turnoslunes += 1
            else:
                print("No hay cupos disponibles.")
        else:
            if nombre_paciente.lower() == martes1 or nombre_paciente.lower() == martes2 or nombre_paciente.lower() == martes3:
                print ("El paciente ya se encuentra registrado este día")
            elif martes1 == "libre":
                martes1 = nombre_paciente.lower()
                cant_turnosmartes += 1
            elif martes2 == "libre":
                martes2 = nombre_paciente.lower()
                cant_turnosmartes += 1
            elif martes3 == "libre":
                martes3 = nombre_paciente.lower()
                cant_turnosmartes += 1
            else:
                print ("Ya no hay cupos disponibles")

    if opcion_turnos == 2:
        cancelar_dia = input ("Introduzca el dia del turno que desea cancelar, lunes o martes (1/2): ")
        while not cancelar_dia.isdigit() or int(cancelar_dia) not in [1, 2]:
            cancelar_dia = input ("Introduzca un dia valido (1/2): ")
        cancelar_paciente = input ("Introduzca el nombre del paciente: ")
        while not cancelar_paciente.isalpha():
            cancelar_paciente = input ("Introduzca un nombre valido: ")
        if cancelar_dia == "1":
            if (cancelar_paciente != lunes1 and cancelar_paciente != lunes2 and cancelar_paciente != lunes3 and cancelar_paciente != lunes4):
                print ("Error: el paciente no se encuentra registrado. ")
            elif lunes1 == cancelar_paciente:
                lunes1 = "libre"
                cant_turnoslunes -= 1
                print ("Se eliminó el turno con exito.")
            elif lunes2 == cancelar_paciente:
                lunes2 = "libre"
                cant_turnoslunes -= 1
                print ("Se eliminó el turno con exito.")
            elif lunes3 == cancelar_paciente:
                lunes3 = "libre"
                cant_turnoslunes -= 1
                print ("Se eliminó el turno con exito.")
            elif lunes4 == cancelar_paciente:
                lunes4 = "libre"
                cant_turnoslunes -= 1
                print ("Se eliminó el turno con exito.")
        else:
            if (cancelar_paciente != martes1 and cancelar_paciente != martes2 and cancelar_paciente != martes3 and cancelar_paciente):
                print ("Error: el paciente no se encuentra registrado. ")
            elif martes1 == cancelar_paciente:
                martes1 = "libre"
                cant_turnosmartes -= 1
                print ("Se eliminó el turno con exito.")
            elif martes2 == cancelar_paciente:
                martes2 = "libre"
                cant_turnosmartes -= 1
                print ("Se eliminó el turno con exito.")
            elif martes3 == cancelar_paciente:
                martes3 = "libre"
                cant_turnosmartes -= 1
                print ("Se eliminó el turno con exito.")
    if opcion_turnos == 3:
        dia_agenda = input ("De que dia desea ver los turnos? Lunes o martes?(1/2): ")
        while not dia_agenda.isdigit () or int(dia_agenda) not in [1, 2]:
            dia_agenda = input ("Introduzca un dia valido (1/2): ")
        if dia_agenda == "1":
            print (f"Turno lunes: \n1.{lunes1}\n 2.{lunes2}\n 3.{lunes3}\n 4.{lunes4}")
        if dia_agenda == "2":
            print (f"Turno martes: \n1.{martes1}\n 2.{martes2}\n 3.{martes3}")
    if opcion_turnos == 4:
        print (f"Turno lunes: \n1.{lunes1}\n 2.{lunes2}\n 3.{lunes3}\n 4.{lunes4}")
        print (f"Turno martes: \n1.{martes1}\n 2.{martes2}\n 3.{martes3}")
        if cant_turnoslunes > cant_turnosmartes:
            print ("El dia lunes tiene mas turnos.")
        elif cant_turnoslunes < cant_turnosmartes:
            print ("El dia martes tiene mas turnos.")
        else:
            print ("Los dos dias tienen la misma cantidad de turnos")
    if opcion_turnos == 5:
        break