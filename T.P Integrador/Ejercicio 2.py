#2-) "Acceso al Campus y Menú Seguro"
usuario_correcto = "alumno"
clave_correcta =  "python123"
intentos = 0
usuario = input ("Introduzca el usuario: ")
clave = input ("Introduzca la contraseña: ")
while usuario != usuario_correcto or clave != clave_correcta :
        usuario = input ("Vuelva a intentar\n usuario: ")
        clave = input ("contraseña: ")
        intentos += 1
        if intentos == 3:
            print ("Cuenta bloqueada")
            break

inscripcion = "Inscripto"
mensaje = "El secreto para salir adelante es empezar"

while usuario == usuario_correcto and clave == clave_correcta:
    print ("1. Ver estado de inscripcion")
    print ("2. Cambiar clave")
    print ("3. Mostrar mensaje motivacional")
    print ("4. Salir")
    opcion = input ("")
    if opcion.isdigit () == False:
        print ("Introduzca un número válido")
        continue
    opcion = int (opcion)
    if opcion > 4 or opcion <0:
        print ("Opción fuera de rango")
        continue
    if opcion == 1:
        print (f"{inscripcion}")
    elif opcion == 2:
        nueva_clave = input ("Introduzca la nueva clave, debe contener minimo 6 caracteres: ")
        conf_nueva_clave = input ("Confirme la nueva clave: ")
        if len(nueva_clave) < 6:
            print ("Minimo 6 caracteres.")
        elif conf_nueva_clave != nueva_clave:
            print ("Las claves no coinciden, vuelve a intentar.")
        else:
            clave_correcta = nueva_clave
            print ("Clave cambiada con exito")
    if opcion == 3: 
        print (f"{mensaje}")
    if opcion == 4:
        break