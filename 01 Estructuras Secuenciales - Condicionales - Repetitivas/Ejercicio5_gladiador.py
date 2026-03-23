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