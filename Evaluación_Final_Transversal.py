def eliminar_prenda(codigo,prendas,bodega):
    if buscar_codigo(codigo,bodega):
        del prendas[codigo]
        del bodega[codigo]
        return True
    return False
def agregar_prenda(nuevo_codigo, nombre, categoria, talla, color, material, unisex_b,precio, unidades,prendas,bodega):
    if not buscar_codigo(nuevo_codigo,bodega):
        prendas[nuevo_codigo]=[nombre,categoria,talla,color,material,unisex_b]
        bodega[nuevo_codigo]=[precio,unidades]
        return True
    return False
def valida_codigo(nuevo_codigo,bodega):
    if not buscar_codigo(nuevo_codigo,bodega):
        vacio=0
        for letra in nuevo_codigo:
            if letra == " ":
                vacio+=1
        if nuevo_codigo!="" and len(nuevo_codigo)!=vacio:
            return True
        else:
            return False
    return False
def valida_nombre(nombre):
        vacio=0
        for letra in nombre:
            if letra == " ":
                vacio+=1
        if nombre!="" and len(nombre)!=vacio:
            return True
        return False
def valida_categoria(categoria):
        vacio=0
        for letra in categoria:
            if letra == " ":
                vacio+=1
        if categoria!="" and len(categoria)!=vacio:
            return True
        return False
def valida_talla(talla):
        vacio=0
        for letra in talla:
            if letra == " ":
                vacio+=1
        if talla!="" and len(talla)!=vacio:
            return True
        return False
def valida_color(color):
        vacio=0
        for letra in color:
            if letra == " ":
                vacio+=1
        if color!="" and len(color)!=vacio:
            return True
        return False
def valida_material(material):
        vacio=0
        for letra in material:
            if letra == " ":
                vacio+=1
        if material!="" and len(material)!=vacio:
            return True
        return False
def es_unisex(unisex):
    if unisex.lower() == "s":
        return True
    elif unisex.lower() == "n":
        return False
    else:
        return -1
def valida_precio(precio):
    try:
        precio=int(precio)
        if precio>0:
            return True
        else:
            return False
    except ValueError:
        return False        
def valida_unidades(unidades):
        try:
            unidades=int(unidades)
            if unidades>=0:
                return True
            else:
                return False
        except ValueError:
            return False 
def actualizar_precio(codigo, nuevo_precio,bodega):
    if buscar_codigo(codigo,bodega):
        for clave, valor in bodega.items():
            if codigo.upper()==clave.upper():
                valor[0]=nuevo_precio
        return True
    return False
def buscar_codigo(codigo,bodega):
    if codigo in bodega:
        return True
    return False
def busqueda_precio(p_min, p_max,prendas,bodega):
    busqueda=[]
    for clave,valor in bodega.items():
        if p_min<=int(valor[0])<=p_max and int(valor[1])>0:
            busqueda.append(f"{prendas[clave][0]}--{clave}.")
    busqueda.sort()
    if busqueda:
        print(*busqueda, sep="\n")
    else:
        print("No hay prendas en ese rango de precios.")
def unidades_categoria(categoria,prendas,bodega):
    acumulado=0
    for clave,valor in prendas.items():
        if categoria.lower()==valor[1].lower():
            acumulado+=bodega[clave][1]
    print(f"Quedan {acumulado} prendas para la categoria '{categoria}'")
def leer_opcion():
    try:
        opcion=int(input("OP: "))
        if 0<opcion<7:
            return opcion
        else:
            print("Ingrese una opcion valida (1-6).")
    except ValueError:
        print("Debe ingresar solo nros enteros entre 1-6.")
def menu():
    print('''
   ========== MENÚ PRINCIPAL ==========
1. Unidades por categoría
2. Búsqueda de prendas por rango de precio
3. Actualizar precio de prenda
4. Agregar prenda
5. Eliminar prenda
6. Salir
==========================================''')
def main():
    prendas = {
    'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon',True],
    'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
    'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester',True],
    'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
    'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon',True],
    'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon',False]
    }
    bodega = {
    'S001': [7990, 12],
    'S002': [19990, 0],
    'S003': [29990, 3],
    'S004': [24990, 6],
    'S005': [17990, 8],
    'S006': [14990, 2]
    }
    while True:
        menu()
        opcion= leer_opcion()
        if opcion == 1:
            categoria=input("Ingrese el tipo de prenda para realizar la busqueda: ").lower()
            unidades_categoria(categoria,prendas,bodega)
        elif opcion ==2:
            while True:
                try:
                    p_min=int(input("ingrese el precio minimo para la busqueda: "))
                    p_max=int(input("ingrese el precio maximo para la busqueda: "))
                              
                except ValueError:
                    print("Debe ingresar valores enteros")   
                if p_min<p_max:
                        busqueda_precio(p_min, p_max,prendas,bodega)
                        break
                else:
                    print("El precio minimo no puede ser mayor al maximo.\n")               
        elif opcion ==3:
            while True:
                codigo=input("Indique el codigo de la prenda para actualizar el precio: ").upper()
                try:
                    nuevo_precio=int(input("Ingrese el nuevo precio para la prenda: "))
                except ValueError:
                    print("Ingrese solo numeros.")
                if actualizar_precio(codigo, nuevo_precio,bodega):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                otro_cambio=input("¿Desea actualizar otro precio (s/n)?: ").lower()
                if otro_cambio=="n":
                    break
        elif opcion ==4:
            nuevo_codigo=input("Ingrese el nuevo codigo para la prenda: ").upper()
            codigo_b=valida_codigo(nuevo_codigo,bodega)
            nombre=input("Ingrese el nombre de la prenda: ").lower()
            nombre_b=valida_nombre(nombre)
            categoria=input("Ingrese la categoria de la prenda: ").lower()
            categoria_b=valida_categoria(categoria)
            talla=input("Ingrese la talla de la prenda: ").upper()
            talla_b=valida_talla(talla)
            color=input("Ingrese el color de la prenda: ").lower()
            color_b=valida_color(color)
            material=input("Ingrese el material de la prenda: ").lower()
            material_b=valida_material(material)
            unisex=input("La prenda es unisex (s/n)?: ").lower()
            unisex_b=es_unisex(unisex)
            precio=input("Ingrese el precio de la nueva prenda: ")
            precio_b=valida_precio(precio)
            unidades=input("Indique la cantidad de unidades de la nueva prenda: ")
            unidades_b=valida_unidades(unidades)
            if codigo_b and nombre_b and categoria_b and talla_b and color_b and material_b and unisex!=-1 and precio_b and unidades_b:
                if agregar_prenda(nuevo_codigo, nombre, categoria, talla, color, material, unisex_b,precio, unidades,prendas,bodega):
                    print("Prenda agregada")
                else:
                    print("El código ya existe")
            else:
                if not codigo_b:
                    print("El codigo no debe estar en uso,tampoco debe estar vacio ni ser solo espacios en blanco.")
                if not nombre_b:
                    print("El nombre no debe estar vacio ni ser solo espacios en blanco.")
                if not categoria_b:
                    print("La categoria no debe estar vacio ni ser solo espacios en blanco.")
                if not talla_b:
                    print("La talla no debe estar vacio ni ser solo espacios en blanco.")
                if not color_b:
                    print("El color no debe estar vacio ni ser solo espacios en blanco.")
                if not material_b:
                    print("El material no debe estar vacio ni ser solo espacios en blanco.")
                if unisex_b==-1:
                    print("Solo debe introducir 's' o 'n'.")
                if not precio_b:
                    print("El precio debe ser un entero mayor a cero.")
                if not unidades_b:
                    print("La cantidad de unidades debe ser un entero mayor o igual a cero.")
        elif opcion ==5:
            elimina_prenda=input("ingrese el codigo de la prende que desea eliminar: ").upper()
            if eliminar_prenda(elimina_prenda,prendas,bodega):
                print("Prenda eliminada")
            else:
                print("El código no existe")
        elif opcion ==6:
            print("Programa finalizado.")
            break
main()