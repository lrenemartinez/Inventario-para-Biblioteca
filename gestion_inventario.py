import csv

def cargarInventario(): #Lee el archivo inventario.csv y carga los datos en una lista de diccionarios.
    libros = []
    try:
        with open('Inventario.csv', 'r', encoding='utf-8-sig') as archivo:
            inventario = csv.reader(archivo)
            encabezados = next(inventario)  # Saltar encabezados por falla al intentar leer con id
            
            print("=== INVENTARIO DE LIBROS ===") #aqui imprimimos la lista de libros con las columnas segun el csv
            for fila in inventario:
                if len(fila) >= 8:
                    libro = {
                        'ID': int(fila[0]),
                        'Título': fila[1],
                        'Autor': fila[2],
                        'Año': int(fila[3]),
                        'Categoría': fila[4],
                        'Editorial': fila[5],
                        'Precio': float(fila[6]),
                        'Cantidad': int(fila[7])
                    }
                    libros.append(libro)
                    
                    print(f"ID: {libro['ID']} -- Título: {libro['Título']} -- Autor: {libro['Autor']} -- Año: {libro['Año']} ") #imprime los campos principales
            
            print(f"\nTotal de libros en el inventario: {len(libros)}")
            return libros
            
    except Exception as e:
        print(f"Error: {e}")
        return []

def buscarLibroPorTitulo(libros, tituloParcial): #Busca un libro por título aceptando mayusculas y minusculas
    busquedaLibros = []
    
    for libro in libros:
        if tituloParcial.lower() in libro['Título'].lower():
            busquedaLibros.append(libro) #busca el titulo parcial siempre y cuando este en el titulo
    
    if busquedaLibros:
        print(f"\n=== LIBROS ENCONTRADOS CON '{tituloParcial.upper()}' ===")
        for libro in busquedaLibros:
            print(f"ID: {libro['ID']}")
            print(f"Título: {libro['Título']}")
            print(f"Autor: {libro['Autor']}")
            print(f"Año: {libro['Año']}")
            print(f"Categoría: {libro['Categoría']}")
            print(f"Editorial: {libro['Editorial']}")
            print(f"Precio: ${libro['Precio']:.2f}")
            print(f"Cantidad: {libro['Cantidad']}")
            print("-" * 40)
        return busquedaLibros[0] #retorna al menu de opciones
    else:
        print(f"\nNo se encontró ningún libro llamado: '{tituloParcial}'")#retorna none con mensaje
        return None

def agregarLibro(libros): #Agrega un nuevo libro al inventario solo si el ID no está repetido. Guarda el nuevo libro en el archivo CSV.
    print("\n=== AGREGAR NUEVO LIBRO ===")
    
    try:
        #iniciamos las solicitudes de datos
        id_nuevo = int(input("ID del libro: ")) 
        
        for libro in libros: # Verificamos si el ID ya existe
            if libro['ID'] == id_nuevo:
                print(f"Ya existe un libro con el ID {id_nuevo}. digita un nuevo ID.")
                return False
        
        titulo = input("Título: ")
        autor = input("Autor: ")
        año = int(input("Año: "))
        categoria = input("Categoría: ")
        editorial = input("Editorial: ")
        precio = float(input("Precio: "))
        cantidad = int(input("Cantidad: "))
        
        nuevoLibro = { #lista donde se almacenara el nuevo libro agregado
            'ID': id_nuevo,
            'Título': titulo,
            'Autor': autor,
            'Año': año,
            'Categoría': categoria,
            'Editorial': editorial,
            'Precio': precio,
            'Cantidad': cantidad
        }

        libros.append(nuevoLibro) #se agrega a la lista en memoria mientras el bucle continue
        
        with open('Inventario.csv', 'a', newline='', encoding='utf-8') as archivo: #se realiza el guardado de los datos en el csv mientras estan aun en memoria con el bucle en uso
            libroAgregado = csv.writer(archivo)
            libroAgregado.writerow([
                nuevoLibro['ID'],
                nuevoLibro['Título'],
                nuevoLibro['Autor'],
                nuevoLibro['Año'],
                nuevoLibro['Categoría'],
                nuevoLibro['Editorial'],
                nuevoLibro['Precio'],
                nuevoLibro['Cantidad']
            ])
        
        print(f"\nLibro '{titulo}' añadido al inventario!")
        return True
        
    except ValueError:
        print("Ingresar números válidos para ID, Año, Precio y Cantidad")
        return False
    except Exception as e:
        print(f"Error al agregar libro: {e}")
        return False

def librosPorAutor(libros, buscarPorAutor):#Imprime la lista de libros escritos por el autor ingresado
    librosDelAutor = []
    
    for libro in libros:
        if libro['Autor'].lower() == buscarPorAutor.lower():
            librosDelAutor.append(libro)
    
    if librosDelAutor:
        print(f"\n=== LIBROS DE {buscarPorAutor.upper()} ===")
        for libro in librosDelAutor:
            print(f"Título: {libro['Título']}, Año: {libro['Año']}, "
                  f"Categoría: {libro['Categoría']}, Precio: ${libro['Precio']:.2f}")
        print(f"Total: {len(librosDelAutor)} libros en inventario")
    else:
        print(f"\nNo se encontraron libros del autor: '{buscarPorAutor}'")

def menu(): #menu de opciones para la gestion del inventario
    libros = cargarInventario()
    
    while True:
        print("\n" + "="*50)
        print("BLIBLIOTECA UEES - INVENTARIO")
        print("="*50)
        print("1. Cargar inventario")
        print("2. Buscar libro por título")
        print("3. Agregar nuevo libro")
        print("4. Buscar libros por autor")
        print("5. Salir")
        
        opcion = input("\nSelecciona una opción: ")
        
        if opcion == '1':
            libros = cargarInventario()
            
        elif opcion == '2':
            if not libros:
                print("Primero debes cargar el inventario (opción 1)")
            else:
                titulo = input("Ingresa el título a buscar: ")
                buscarLibroPorTitulo(libros, titulo)
                
        elif opcion == '3':
            if not libros:
                print("Primero debes cargar el inventario (opción 1)")
            else:
                agregarLibro(libros)
                
        elif opcion == '4':
            if not libros:
                print("Primero debes cargar el inventario (opción 1)")
            else:
                autor = input("Ingresa el nombre del autor: ")
                librosPorAutor(libros, autor)
                
        elif opcion == '5':
            print("¡Gracias!")
            break
            
        else:
            print("Upps!!! no seleccionaste nada! \nPor favor, selecciona del menu del 1-5.")

if __name__ == "__main__":
    menu()