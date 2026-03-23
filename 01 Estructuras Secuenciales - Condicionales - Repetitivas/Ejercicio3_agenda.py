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
                dia = input("Elegir día (1= Lunes, 2 = Martes): ")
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