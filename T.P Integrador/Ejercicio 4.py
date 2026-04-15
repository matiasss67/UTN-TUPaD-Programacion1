# 4-) Escape Room - La Boveda
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

racha_forzar = 0 

print("Sos un agente que intenta abrir una bóveda con 3 cerraduras.")
print("Tenés energía y tiempo limitados.\n")

nombre_agente = input("Introduzca el nombre del agente: ")
while not nombre_agente.isalpha():
    nombre_agente = input("Solo se permiten letras. Reingrese: ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("\n El sistema se bloqueó por la alarma. PERDISTE.")
        break


    print("\n--- ESTADO ---")
    print("Energía:", energia)
    print("Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras_abiertas)
    print("Alarma:", alarma)
    print("Código parcial:", codigo_parcial)

    print("\n¿Qué vas a hacer?")
    print("1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    opcion = input("Seleccione opción: ")
    while not opcion.isdigit() or int(opcion) not in [1, 2, 3]:
        opcion = input("Opción inválida. Ingrese 1, 2 o 3: ")

    opcion = int(opcion)

    if opcion == 1:
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        if racha_forzar == 3:
            print(" Forzaste demasiado seguido. La cerradura se trabó.")
            alarma = True
            racha_forzar = 0
        else:
            if energia < 40:
                print(" Riesgo de alarma. Elegí un número del 1 al 3:")
                num = input("Número: ")
                while not num.isdigit() or int(num) not in [1, 2, 3]:
                    num = input("Ingrese un número válido (1-3): ")
                
                if int(num) == 3:
                    alarma = True
                    print(" Se activó la alarma!")

            if not alarma:
                cerraduras_abiertas += 1
                print(" Abriste una cerradura!")

    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        print("Hackeando...")
        for i in range(4):
            codigo_parcial += "A"
            print("Progreso:", codigo_parcial)

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print(" Hackeo exitoso! Se abrió una cerradura.")

    elif opcion == 3:
        energia += 15
        if energia > 100:
            energia = 100

        tiempo -= 1
        racha_forzar = 0

        if alarma:
            energia -= 10
            print(" La alarma consume energía extra.")

        print(" Descansaste.")

if cerraduras_abiertas == 3:
    print("\n VICTORIA! Abriste la bóveda.")
elif energia <= 0 or tiempo <= 0:
    print("\n DERROTA! Te quedaste sin recursos.")

