planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
    
}
    
inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15],
    }
     
def buscar_codigo(codigo):
    return codigo.upper() in  inscripciones

def cupos_tipo(tipo):
    total = 0
    for cod  in planes:
        datos_plan = planes[cod]
        if datos_plan ['tipo'].lower() == tipo.lower():
            if cod in inscripciones:
                total += inscripciones [cod][1]
                print(f"el total de cupos disponibles es: {total}")

def busqueda_precio(p_min, p_max):
    encontrados = []
    for cod in inscripciones:
        precio = inscripciones[cod][0]
        cupos = inscripciones[cod][1]
        if p_min <= precio <= p_max and cupos >0:
            nombre = planes[cod]['nombre']
            encontrados.append(f"{nombre}----{cod}")

    encontrados.sort()
    if encontrados:
        print(f"los planes encontrados son: {encontrados}")
    else:
        print("no hay planes en ese rango de precios.")

def actualizar_precio(codigo ,nuevos_precios):
    if buscar_codigo(codigo):
        cod_up = codigo.upper()
        inscripciones[cod_up][0] = nuevos_precios
        return True
    return False

def v_codigo(c):
    return c.strip() != ""and c.upper() not in inscripciones

def v_nombre(n):
    return n.strip() != ""
def v_tipo(t):
    return t.lower() in ['mensual',    'trimestral', 'anual']

def v_duracion (d):
    return d.isdigit() and int(d) >0

def v_precio (p):
    return p.isdigit() and int(p) >0

def v_cupos(c):
    return c.isdigit() and int(c) >=0

def agregar_plan(codigo ,nombre ,tipo ,duracion ,acceso_piscina,incluye_clases,horario,precio,cupos):
    cod_up = codigo.upper()
    if cod_up in inscripciones:
        return False
    planes[cod_up] = {
        'nombre': nombre, 
        'tipo':tipo.lower(),
        'duracion': int(duracion),
        'acceso_piscina' : acceso_piscina.lower(),
        'incluye_clases' : incluye_clases.lower(),
        'horario': horario
    }
    inscripciones[cod_up] = [int(precio), int(cupos)]
    return True

def eliminar_plan(codigo):
    if buscar_codigo(codigo):
        cod_up = codigo.upper()
        del planes[cod_up]
        del inscripciones[cod_up]
        return True
    return False

while True:
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("=====================================")
    
    opcion = input("ingrese una opcion:")

    if opcion == "1":
        tipo = input("ingrese el tipo de plan que desea agregar (mensual/trimestral/anual): ")
        cupos_tipo(tipo)

    elif opcion == "2":
        while True:
            try:
                p_min = int(input("ingrese el precio minimo deseado: "))
                p_max = int(input("ingrese el pracio maximo: "))
                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                 break
                print("error: valores invalidos deben ser >= 0 y el minimo mayor o igual al precio maximo ")
            except ValueError:
                print("tiene que ingresar valores enteros")
        busqueda_precio(p_min,p_max)
    elif opcion == "3":
        while True:
            cod = input("ingrese codigo del plan: ")
            try:
                n_precio = int(input("ingrese el nuevo precio: "))
                if n_precio >0:
                    if actualizar_precio(cod,n_precio):
                        print("precio actualizado de manera exitosa: ")
                    else:
                        print("el codigo no existe")
                else:
                    print("el precio debe ser mayor a cero")
            except ValueError:
                print("debe ingresar un numero entero: ")
            resp = input("¿desea actualizar otro precio(s/n): ").lower()
            if resp != "s":
                break
    elif opcion == "4":
        c = input("ingree cogido del plan: ")
        if not v_codigo(c): print("error: codigo vacio o ya existe. "); continue

        n = input("ingre nombre del plan: ")
        if not v_nombre (n): print("error: el nombre no puede estar vacio. "); continue

        t = input(" ingrese tipo (mensual/trimestral/anual): ")
        if not v_tipo (t): print("error: tipo invalido. "); continue

        d= input("ingrese durcion (meses): ")
        if not v_duracion(d): print("error: debe ser un numero entero mayor a cero: "); continue

        ap =input("¿piscina? (s/n): ")
        ic =input("¿clases? (s/n): ")
        h = input("ingrese horario: ")

        pr = input("ingrese precio: ")
        if not v_precio(pr):print("error: precio debe ser entero o mayor o igual a cero: "); continue

        cu = input ("ingrese cupos: ")
        if not v_cupos(cu): print("error: los cupos tienen que ser mayor o igual a cero: "); continue

        agregar_plan(c,n,t,d,ap,ic,h,pr,cu)
        print("Plan agregado exitosa...")

    elif opcion == "5":
        cod = input("ingrese el codigo del plan que desea eliminar: ")
        if eliminar_plan(cod):
            print("plan eliminado")
        else: 
            print("el codigo seleccionado no existe: ")

    elif opcion == "6":
        print("programa finalizado: ")
        break
