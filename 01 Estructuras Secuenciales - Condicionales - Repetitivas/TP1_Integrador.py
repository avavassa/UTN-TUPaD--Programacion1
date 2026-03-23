################################################
# EJERCICIO 1 - "Caja del Kiosco"              #
################################################

total_sin_descuentos = 0
total_con_descuentos = 0

# pide nombre de cliente y valida
nombre = input("Ingrese nombre de cliente: ")
while not nombre.isalpha():
    nombre = input("Ingrese nombre válido (únicamente letras): ")

# solicita cantidad de productos
cantidad_productos = (input("Ingrese cantidad de productos: "))
while not cantidad_productos.isdigit(): # valida que solo se ingresen numeros
    cantidad_productos = (input("Ingrese cantidad de productos en números enteros positivos: "))
while int(cantidad_productos) <= 0: # valida cantidad positiva
    cantidad_productos = int(input("Ingrese una cantidad positiva: "))

cantidad_productos = int(cantidad_productos) # castea string a numero entero

# solicita precio y valida
for i in range(int(cantidad_productos)):
    precio = input(f"Indique el precio del producto {i+1}: ")
    while not precio.isdigit():
        precio = input("Por favor, indique el precio del producto en números enteros positivos: ")
    while int(precio) <= 0:
        precio = int(input("Ingrese una cantidad positiva: "))
    precio = int(precio)
    
    # pregunta por el descuento
    tiene_descuento = input("Indique si el producto tiene descuento (S/N): ").lower()
    while not (tiene_descuento == 'n' or tiene_descuento == 's'):
        tiene_descuento = input("Indique si el producto tiene descuento (S/N): ").lower()
    
    # calculo de subtotal
    total_sin_descuentos += precio

    if tiene_descuento == 's': # aplica descuento
        precio *= 0.9
    
    total_con_descuentos += precio

# Muestra resumen total
print(f"""
    Cliente: {nombre}
    Total sin descuentos: ${total_sin_descuentos}
    Total con descuentos: ${total_con_descuentos}
    Ahorro total: ${(total_sin_descuentos - total_con_descuentos):.2f}
    Promedio: ${(total_con_descuentos/cantidad_productos):.2f}
    """)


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


################################################
# EJERCICIO 3 - “Agenda de Turnos con Nombres” #
################################################

# PIDE NOMBRE Y VALIDA ENTRADA
operador = input("Ingrese nombre del operador: ").title()
while not operador.isalpha():
    operador = input("Ingrese únicamente caracteres alfabéticos: ").title()

# VARIABLES DE TURNOS
TOTAL_TURNOS_LUNES = 4
lunes1 = 'libre'
lunes2 = 'libre'
lunes3 = 'libre'
lunes4 = 'libre'
libres_lunes = TOTAL_TURNOS_LUNES

TOTAL_TURNOS_MARTES = 3
martes1 = 'libre'
martes2 = 'libre'
martes3 = 'libre'
libres_martes = TOTAL_TURNOS_MARTES

# MUESTRA MENU Y VALIDA OPCION
opcion = ""
while opcion != '5':
    opcion = input("""
    Menú:
    1. Reservar turno
    2. Cancelar turno
    3. Ver agenda del día
    4. Ver resumen general
    5. Cerrar sistema
    """)
    while not opcion.isdigit() or not(1 <= int(opcion) <= 5):
        opcion = input("""
    Indique una opción válida (1-5):
    1. Reservar turno
    2. Cancelar turno
    3. Ver agenda del día
    4. Ver resumen general
    5. Cerrar sistema
    """)
        
    # CASOS
    match int(opcion):
        case 1: # Reserva de turno
            dia = input("Elegir día (1= Lunes, 2 = Martes): ")
            while not dia.isdigit() or not(1 <= int(dia) <= 2): # validaciones
                dia = input("Elegir día (1= Lunes, 2 = Martes)")
            nombre = input("Ingrese nombre del paciente: ").title()
            while not nombre.isalpha():
                nombre = input("Ingrese únicamente caracteres alfabéticos: ").title()
            
            if dia == '1':
                if (nombre == lunes1) or (nombre == lunes2) or (nombre == lunes3) or (nombre == lunes4): # verificar que no este repetido
                    print(f"{nombre} ya tiene un turno reservado en ese día.")
                elif libres_lunes > 0: # verificar que todavia existan turnos libres y agendar un turno en el primer espacio libre
                    if lunes1 == 'libre':
                        lunes1 = nombre                        
                    elif lunes2 == 'libre':
                        lunes2 = nombre
                    elif lunes3 == 'libre':
                        lunes3 = nombre
                    elif lunes4 == 'libre':
                        lunes4 = nombre
                    libres_lunes -= 1
                    print("Turno agendado con éxito.")
                else:
                    print("Ya no quedan turnos libres el día seleccionado.")
            elif dia == '2':
                if (nombre == martes1) or (nombre == martes2) or (nombre == martes3):
                    print(f"{nombre} ya tiene un turno reservado en ese día.")
                elif libres_martes > 0:
                    if martes1 == 'libre':
                        martes1 = nombre
                    elif martes2 == 'libre':
                        martes2 = nombre
                    elif martes3 == 'libre':
                        martes3 = nombre
                    libres_martes -= 1
                    print("Turno agendado con éxito.")
                else:
                    print("Ya no quedan turnos libres el día seleccionado.")

        case 2: # CANCELAR TURNO
            dia = input("Elegir día (1= Lunes, 2 = Martes): ")
            while not dia.isdigit() or not(1 <= int(dia) <= 2): # validaciones
                dia = input("Elegir día (1= Lunes, 2 = Martes)")
            nombre = input("Ingrese nombre del paciente: ").title()
            while not nombre.isalpha():
                nombre = input("Ingrese únicamente caracteres alfabéticos: ").title()
            
            if dia == '1':
                cancelado = False
                if nombre == lunes1:
                    lunes1 = "libre"
                    cancelado = True
                elif nombre == lunes2:
                    lunes2 = "libre"
                    cancelado = True
                elif nombre == lunes3:
                    lunes3 = "libre"
                    cancelado = True
                elif nombre == lunes4:
                    lunes4 = "libre"
                    cancelado = True
                
                if cancelado: # si se cancelo un turno, muestra mensaje de éxito
                    libres_lunes += 1
                    print(f"Turno de {nombre} cancelado con éxito.")
                else: 
                    print("No existen turnos reservados a ese nombre en ese día.")
                
            elif dia == '2':
                cancelado = False
                if nombre == martes1:
                    martes1 = "libre"
                    cancelado = True
                elif nombre == martes2:
                    martes2 = "libre"
                    cancelado = True
                elif nombre == martes3:
                    martes3 = "libre"
                    cancelado = True
                
                if cancelado:
                    libres_martes += 1
                    print(f"Turno de {nombre} cancelado con éxito.")
                else:
                    print("No existen turnos reservados a ese nombre en ese día.")

        case 3: # VER AGENDA DEL DIA
            dia = input("Elegir día (1= Lunes, 2 = Martes): ")
            while not dia.isdigit() or not(1 <= int(dia) <= 2): # validacion
                dia = input("Elegir día (1= Lunes, 2 = Martes): ")
            if dia == '1':
                print(f"""
                AGENDA DEL LUNES
                Turno 1: {lunes1}
                Turno 2: {lunes2}
                Turno 3: {lunes3}
                Turno 4: {lunes4}
                    """)
            elif dia == '2':
                print(f"""
                AGENDA DEL MARTES
                Turno 1: {martes1}
                Turno 2: {martes2}
                Turno 3: {martes3}
                """)

        case 4: # VER RESUMEN GENERAL
            mas_turnos = 0      # determinar dia con mas turnos disponibles
            if libres_lunes > libres_martes:
                mas_turnos = 'Lunes'
            elif libres_martes > libres_lunes:
                mas_turnos = 'Martes'
            else:
                mas_turnos = 'Empate'
            # contar turnos ocupados
            ocupados_lunes = TOTAL_TURNOS_LUNES - libres_lunes
            ocupados_martes = TOTAL_TURNOS_MARTES - libres_martes
            # mostrar resultados
            if mas_turnos != 'Empate':
                print(f"El día con más turnos disponibles es el {mas_turnos}.")
            else:
                print(f"Todos los días tienen la misma cantidad de turnos disponibles.")
            
            print(f"""
            Lunes: Turnos disponibles: {libres_lunes} | Turnos ocupados: {ocupados_lunes}
            Martes: Turnos disponibles: {libres_martes} | Turnos ocupados: {ocupados_martes}
                """)                    

        case 5: # CERRAR SISTEMA
            print(f"Muchas gracias por utilizar nuestro servicio, {operador}.")


################################################
# EJERCICIO 4 - "Escape Room: La Bóveda"       #
################################################

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
forzar_seguidas = 0
codigo_parcial = ""
JuegoSigue = True

# Pide el nombre y valida entrada
nombre = input("Ingrese el nombre del agente: ").title()
while nombre == "" or not nombre.isalpha():
    print("Error: Sólo se permiten letras")
    nombre = input("Ingrese el nombre del agente: ").title()

# Menu
while JuegoSigue:
    print(f"Energía: {energia} | Tiempo restante: {tiempo} | Cerraduras abiertas: {cerraduras_abiertas}")
    opcion = input('''
    Indique la acción a realizar:
    1) Forzar cerradura (costo: -20 energía, -2 tiempo)
    2) Hackear panel (costo: -10 energía, -3 tiempo)
    3) Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10 energía extra)
    ''')
    print()
    while opcion == "" or not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3: # Validacion de opcion de menu
        print("Error: Sólo se permiten números (1-3) ")
        opcion = input('''
        Indique la acción a realizar:
        1) Forzar cerradura (costo: -20 energía, -2 tiempo)
        2) Hackear panel (costo: -10 energía, -3 tiempo)
        3) Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10 energía extra)
        ''')
        print()

    # Casos
    match int(opcion):
        case 1: # Forzar cerradura
            if energia < 40: # Riesgo de alarma
                numero = input("Elige un número (1-3): ") # Si elige 3 la alarma suena
                while numero == "" or not numero.isdigit() or int(numero) < 1 or int(numero) > 3: # Validacion de opcion
                    numero = input("Error: Sólo se permiten números (1-3) ")
                if int(numero) == 3:
                    alarma = True
                print("¡Atención! La alarma empezó a sonar!")
                print()
            if forzar_seguidas == 2: # ANTI-SPAM
                alarma = True
                print("¡Atención! La cerradura se trabó y suena la alarma!")
                print()
            elif not(alarma) and forzar_seguidas < 3: # si no hay alarma y anti spam activos
                cerraduras_abiertas += 1
                print(f"Forzaste la cerradura y se abrió.")
                print()
            energia -= 20
            tiempo -= 2
            forzar_seguidas += 1

        case 2: # Hackear panel
            forzar_seguidas = 0 # corta racha de forzar seguidas
            energia -= 10
            tiempo -= 3
            for i in range(4):
                print(f"Hackeando panel... paso {i+1}")
                codigo_parcial += "A"
            if len(codigo_parcial) >= 8:
                cerraduras_abiertas += 1
            print()

        case 3: # Descansar
            tiempo -= 1
            forzar_seguidas = 0 # corta racha de forzar seguidas
            energia_extra = 15
            if alarma:
                energia_extra -= 10
            if (energia + energia_extra) <= 100: # solo incrementa energia si la energia no va a superar 100
                energia += energia_extra
            else:
                energia = 100
            print()

    # Bloqueo por alarma
    bloqueo = (alarma and tiempo <= 3)
    # Verificacion si juego sigue
    if energia <= 0 or tiempo <= 0 or cerraduras_abiertas >= 3 or bloqueo:
        JuegoSigue = False

# Final del juego - muestra resultado
if cerraduras_abiertas == 3:
    print(f"¡VICTORIA! {nombre} ha ganado.")
elif energia <= 0 or tiempo <= 0:
    print(f"¡DERROTA! {nombre} no logró escapar a tiempo.")
elif bloqueo:
    print(f"¡DERROTA! Bloqueado por alarma.")


################################################
# EJERCICIO 5 - "Arena del Gladiador"          #
################################################

# CONFIGURACION DEL PERSONAJE
nombre_gladiador = input("Ingrese el nombre del gladiador: ").title()
while nombre_gladiador == "" or not nombre_gladiador.isalpha():
    print("Error: Solo se permiten letras")
    nombre_gladiador = input("Ingrese el nombre del gladiador: ").title()

# VARIABLES
vida_gladiador = 100
vida_enemigo = 100
pociones_vida = 3 
danio_base_gladiador = 15 
danio_base_enemigo = 12
turno_gladiador = True

# CICLO DE COMBATE
while turno_gladiador:
    print(f"""
    La vida de {nombre_gladiador} es {vida_gladiador}
    La vida del enemigo es {vida_enemigo}
    Cantidad de pociones de cura disponibles {pociones_vida}
    """)
    opcion = input('''
        Indique la accion a realizar:
        1) Ataque pesado
        2) Ataque por rafaga
        3) Curar
        ''')
    while opcion == "" or not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3: # validacion de opcion
        print("Error: Solo se permiten numeros (1-3).")
        opcion = input('''
        Indique la accion a realizar:
        1) Ataque pesado
        2) Ataque por rafaga
        3) Curar
        ''')
    opcion = int(opcion)
    match opcion:
        case 1: # Ataque pesado
            if vida_enemigo < 20: # Golpe critico
                danio_critico = int(1.5 * danio_base_gladiador)
                vida_enemigo -= danio_critico
                print(f"Atacaste al enemigo por {danio_critico} puntos de daño")
            else:
                vida_enemigo -= danio_base_gladiador
                print(f"Atacaste al enemigo por {danio_base_gladiador} puntos de daño")
        case 2: # Rafaga veloz
            for _ in range(3):
                vida_enemigo -= 5
                print("> Golpe conectado por 5 de daño")
        case 3: # Opcion de cura
            if pociones_vida > 0: # Solo cura si quedan pociones
                vida_gladiador += 30
                pociones_vida -= 1
                print(f"""
                Te curaste, tu vida sube a {vida_gladiador}
                Quedan {pociones_vida} pociones restantes
                """)
            else:
                print("""
                No dispone de más pociones de vida
                Pierdes el turno
                """)
    # EL ENEMIGO ATACA SI ESTA VIVO
    if vida_enemigo > 0:
        vida_gladiador -= danio_base_enemigo
        print(f"¡El enemigo te atacó por {danio_base_enemigo} puntos de daño!")
    # VERIFICA SI EL JUEGO SIGUE - solo sigue si uno de los dos esta vivo
    if vida_enemigo <= 0 or vida_gladiador <= 0: 
        turno_gladiador = False

# FINAL DEL JUEGO - muestra los resultados
if vida_gladiador > 0:
    print(f"¡VICTORIA! {nombre_gladiador} ha ganado la batalla.")
else:
    print(f"DERROTA. {nombre_gladiador} ha caído en combate.")