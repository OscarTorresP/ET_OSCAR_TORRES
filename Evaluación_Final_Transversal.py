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
    'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon',
    True],
    'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
    'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester',
    True],
    'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
    'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon',
    True],
    'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon',
    False]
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
            pass
        elif opcion ==4:
            pass
        elif opcion ==5:
            pass
        elif opcion ==6:
            print("Programa finalizado.")
            break
main()