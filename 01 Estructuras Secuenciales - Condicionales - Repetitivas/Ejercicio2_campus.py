##################################################
# EJERCICIO 2 - “Acceso al Campus y Menú Seguro” #
##################################################

# Credenciales
USUARIO_CORRECTO = "alumno"
CLAVE_CORRECTA = "python123"

# INTENTO DE LOGIN Y VERIFICACION
intentos = 0
credenciales_correctas = False

while intentos < 3 and not credenciales_correctas: # maximo de 3 intentos
    usuario = input("Ingrese su usuario: ")
    clave = input("Ingrese su clave: ")
    credenciales_correctas = (usuario == USUARIO_CORRECTO and clave == CLAVE_CORRECTA)
    intentos += 1

# LOGIN LOGRADO: MOSTRAR MENU
if credenciales_correctas:
    print("Login exitoso.")
    print()
    opcion = None

    while opcion != "4":
        opcion = input("""
        Menu: 
        1. Ver estado de inscripción
        2. Cambiar clave
        3. Mostrar mensaje motivacional
        4. Salir
        """)
        print()
        while (not opcion.isdigit() or (int(opcion) < 1 or int(opcion) > 4)): # Validacion de opcion de menu
            opcion = input("Error: ingrese una opción valida (1-4): ")
            print()

        # CASOS
        if opcion == '1': # Muestra estado de inscripcion
            print("Inscripto.")
            print()

        elif opcion == '2': # Cambio de clave
            nueva_clave = input("Ingrese nueva clave (6 caracteres): ")
            while len(nueva_clave) < 6: # validacion de longitud de clave
                nueva_clave = input("Error: mínimo 6 caracteres. ")
            confirmacion = input("Por favor, confirme su nueva clave: ")
            while confirmacion != nueva_clave: # validacion de confirmacion de clave
                confirmacion = input("Las claves no coinciden. Por favor, vuelva a confirmar su clave: ")
            print("Cambio de clave exitoso.")
            print()

        elif opcion == '3': # Mensaje motivacional
            print("Cada bug que resolvés te convierte en alguien que ya sabe cómo resolver ese bug.")
            print()

        elif opcion == '4': # al salir del menu, muestra mensaje de deslogueo
            print("Deslogueado.")
            print()
else: # bloqueo de cuenta
    print("Cantidad máxima de intentos superada. Cuenta bloqueada.")