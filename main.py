# ejercicio 1
bandera = True
bandera2 = True
total_sin_descuento = 0
total_con_descuento = 0

while bandera:
    nombre = input("ingresa tu nombre: ")
    if nombre.isalpha():
        print("bienvenido al sistema")
        bandera = False
    else:
        print("error, solo debe ingresar letras")

while bandera2:
        productos = input("ingrese la cantidad de productos: ")
        if productos.isdigit():
            productos = int(productos)
            bandera2 = False
        else:
             print("error, no colocar letras")
        
for i in range(productos):
    while True:
        p = input(f"Precio del producto: ")
        if p.isdigit():
            precio_actual = int(p)
            break
        print("error: ingrese un precio válido")
    
    total_sin_descuento += precio_actual 
    
    while True:
        tiene_desc = input("¿Tiene descuento? (S/N): ").lower() 
        if tiene_desc == "s":
            descuento = precio_actual * 0.10
            precio_final_prod = precio_actual - descuento
            total_con_descuento += precio_final_prod
            break
        elif tiene_desc == "n":
            total_con_descuento += precio_actual
            break
        else:
            print("Error: Use S o N.")

ahorro = total_sin_descuento - total_con_descuento

print("-" * 30)
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento}")
print(f"Ahorro total: ${ahorro}")
print("-" * 30)




# Ejercicio 2 

usuariocorrecto = "alumno"
clavecorrecta = "python123"
intentos = 3
acceso = False

# LOGIN
while intentos > 0:
    usuario = input("ingresa tu usuario: ")
    clave = input("ingresa tu clave: ")

    if usuario == usuariocorrecto and clave == clavecorrecta:
        print("bienvenido al sistema")
        acceso = True
        break
    else:
        intentos -= 1
        if intentos > 0:
            print(f"Error, te quedan {intentos} intentos")
        else:
            print("Cuenta bloqueada")

# MENU
if acceso:
    bandera = True
    while bandera:
        print("\n1. Ver estado de inscripción")
        print("2. Cambiar clave")
        print("3. Ver mensaje motivacional")
        print("4. Salir")

        numero = input("Elegí una opción: ")

        if not numero.isdigit():
            print("Error: ingrese un número válido")
            continue

        numero = int(numero)

        if numero < 1 or numero > 4:
            print("Error: opción fuera de rango")
            continue

        if numero == 1:
            print("Inscripto")

        elif numero == 2:
            nueva = input("Ingrese nueva clave: ")
            confirmacion = input("Confirme la clave: ")

            if len(nueva) < 6:
                print("Error: mínimo 6 caracteres")
            elif nueva != confirmacion:
                print("Error: las claves no coinciden")
            else:
                clavecorrecta = nueva
                print("Clave cambiada con éxito")

        elif numero == 3:
            print("No te rindas :)")

        elif numero == 4:
            print("Saliendo del sistema...")
            bandera = False

# ejercicio 3
# Turnos (vacíos al inicio)
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

# Validar nombre operador
while True:
    operador = input("Ingrese nombre del operador: ")
    if operador.isalpha():
        break
    else:
        print("Error: solo letras")

# Menú
opcion = ""

while opcion != "5":
    print("\n--- MENU ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Salir")

    opcion = input("Opción: ")


    if not opcion.isdigit():
        print("Error: ingrese un número")
        continue

    if opcion not in ["1", "2", "3", "4", "5"]:
        print("Error: fuera de rango")
        continue

    
    if opcion == "1":
        dia = input("Día (1=Lunes, 2=Martes): ")

        if dia not in ["1", "2"]:
            print("Día inválido")
            continue

        while True:
            nombre = input("Nombre paciente: ")
            if nombre.isalpha():
                break
            else:
                print("Error: solo letras")

        if dia == "1":
            
            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Paciente ya tiene turno")
            else:
                if lunes1 == "":
                    lunes1 = nombre
                elif lunes2 == "":
                    lunes2 = nombre
                elif lunes3 == "":
                    lunes3 = nombre
                elif lunes4 == "":
                    lunes4 = nombre
                else:
                    print("No hay cupos disponibles")

        elif dia == "2":
            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Paciente ya tiene turno")
            else:
                if martes1 == "":
                    martes1 = nombre
                elif martes2 == "":
                    martes2 = nombre
                elif martes3 == "":
                    martes3 = nombre
                else:
                    print("No hay cupos disponibles")

    
    elif opcion == "2":
        dia = input("Día (1=Lunes, 2=Martes): ")

        while True:
            nombre = input("Nombre paciente: ")
            if nombre.isalpha():
                break
            else:
                print("Error: solo letras")

        if dia == "1":
            if lunes1 == nombre:
                lunes1 = ""
            elif lunes2 == nombre:
                lunes2 = ""
            elif lunes3 == nombre:
                lunes3 = ""
            elif lunes4 == nombre:
                lunes4 = ""
            else:
                print("Paciente no encontrado")

        elif dia == "2":
            if martes1 == nombre:
                martes1 = ""
            elif martes2 == nombre:
                martes2 = ""
            elif martes3 == nombre:
                martes3 = ""
            else:
                print("Paciente no encontrado")

    
    elif opcion == "3":
        dia = input("Día (1=Lunes, 2=Martes): ")

        if dia == "1":
            print("\n--- Lunes ---")
            print("1:", lunes1 if lunes1 != "" else "(libre)")
            print("2:", lunes2 if lunes2 != "" else "(libre)")
            print("3:", lunes3 if lunes3 != "" else "(libre)")
            print("4:", lunes4 if lunes4 != "" else "(libre)")

        elif dia == "2":
            print("\n--- Martes ---")
            print("1:", martes1 if martes1 != "" else "(libre)")
            print("2:", martes2 if martes2 != "" else "(libre)")
            print("3:", martes3 if martes3 != "" else "(libre)")

    
    elif opcion == "4":
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1

        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1

        print("\n--- RESUMEN ---")
        print("Lunes ocupados:", ocupados_lunes, "| libres:", 4 - ocupados_lunes)
        print("Martes ocupados:", ocupados_martes, "| libres:", 3 - ocupados_martes)

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate entre días")

print("Sistema cerrado")

# Ejercicio 4

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

racha_forzar = 0  

nombre = ""
while not nombre.isalpha():
    nombre = input("Ingrese su nombre de agente: ")
    if not nombre.isalpha():
        print("Error, solo letras")


while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    if alarma and tiempo <= 3:
        print("Sistema bloqueado por alarma. PERDISTE.")
        break

    print("\n--- ESTADO ---")
    print("Energía:", energia)
    print("Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras_abiertas)
    print("Código parcial:", codigo_parcial)
    print("Alarma:", alarma)


    print("\n1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    opcion = input("Elegí opción: ")

    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Error, opción inválida")
        opcion = input("Elegí opción: ")

    opcion = int(opcion)


    if opcion == 1:
        energia -= 20
        tiempo -= 2
        racha_forzar += 1
        if racha_forzar == 3:
            print("Forzaste demasiadas veces. La cerradura se trabó.")
            alarma = True
            racha_forzar = 0
        else:
            if energia < 40:
                riesgo = input("Riesgo de alarma! Elegí número (1-3): ")

                while not riesgo.isdigit() or int(riesgo) < 1 or int(riesgo) > 3:
                    print("Error")
                    riesgo = input("Elegí número (1-3): ")

                if int(riesgo) == 3:
                    alarma = True
                    print("Se activó la alarma!")

            
            if not alarma:
                cerraduras_abiertas += 1
                print("Abriste una cerradura!")


    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        print("Hackeando")
        for i in range(4):
            print("Paso", i + 1)
            codigo_parcial += "A"

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Hackeo completo! Se abrió una cerradura.")


    elif opcion == 3:
        energia += 15
        if energia > 100:
            energia = 100

        tiempo -= 1
        racha_forzar = 0

        if alarma:
            energia -= 10
            print("Descansar con alarma activa consume más energía.")

        print("Descansaste.")



if cerraduras_abiertas == 3:
    print("VICTORIA! Abriste la bóveda.")
elif energia <= 0 or tiempo <= 0:
    print("DERROTA. Te quedaste sin recursos.")

#Ejercicio 5

# Estadísticas iniciales
vida_gladiador = 100
vida_enemigo = 100
pociones = 3
ataque_pesado_base = 15
ataque_enemigo_base = 12
turno_gladiador = True 


gladiador = input("ingresda el nombre del gladeador: ")
menu = ""

while not gladiador.isalpha():
    print("error, escribi de nuevo")
    gladiador = input("ingresda el nombre del gladeador: ")

while vida_gladiador > 0 and vida_enemigo > 0:
    print(f"{gladiador},  vida de gladiador = {vida_gladiador}, vida de enemigo = {vida_enemigo}")

    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")
    
    menu = input("ingrese un numero: ")
    
    while not menu.isdigit() or int(menu) < 1 or int(menu) > 3:
        print("error, debe ser en el rango solicitado ")
        menu = input("ingrese un numero: ")

    menu = int(menu)

    if menu == 1:
        daño = ataque_pesado_base
        
        if vida_enemigo < 20:
            daño = daño * 1.5
            print("Golpe crítico")

        vida_enemigo -= daño

        print(f"Le hiciste {daño} de daño al enemigo")

        vida_gladiador -= ataque_enemigo_base
        print(f"El enemigo te atacó por {ataque_enemigo_base} de daño")
    
    elif menu == 2:
        print("Inicias una ráfaga de golpes!")
    
        for i in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de daño")
            
        vida_gladiador -= ataque_enemigo_base
        print(f"El enemigo te atacó por {ataque_enemigo_base} de daño")

    elif menu == 3:
        if pociones > 0:
            vida_gladiador += 30
            pociones -= 1
            print("Usaste una poción y recuperaste 30 de vida")
        else:
            print("No te quedan pociones")
        
        vida_gladiador -= ataque_enemigo_base
        print(f"El enemigo te atacó por {ataque_enemigo_base} de daño")
    


if vida_gladiador > 0:
    print("VICTORIA")
else:
    print("DERROTA")