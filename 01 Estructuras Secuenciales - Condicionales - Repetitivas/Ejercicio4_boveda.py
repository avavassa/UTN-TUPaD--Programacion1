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