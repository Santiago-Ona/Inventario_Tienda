# Requerimiento 3: Inventario de tienda
# inventario: Diccionario (dict) para productos y cantidades.
# productos_agotados: Conjunto (set) para registrar productos sin stock.
inventario = {
    "Laptop": 10,
    "Mouse": 50,
    "Teclado": 25,
    "Monitor": 0, # Ejemplo inicial de producto agotado
}
productos_agotados = {"Monitor"} # Inicializado con el ejemplo

def vender_producto(nombre_producto, cantidad_vendida):
    """Resta cantidad al inventario y marca como agotado si es necesario."""
    # .capitalize() asegura que el nombre del producto siempre tenga mayúscula inicial
    nombre = nombre_producto.strip().capitalize() 
    
    if nombre not in inventario:
        print(f"ERROR: Producto '{nombre}' no encontrado en el inventario.")
        return
        
    cantidad_actual = inventario[nombre]
    
    # Comprobar si ya está agotado usando el conjunto
    if nombre in productos_agotados:
        print(f"AVISO: {nombre} está agotado. Venta no procesada.")
        return
        
    if cantidad_actual >= cantidad_vendida:
        # Realizar la venta (resta en el diccionario)
        inventario[nombre] -= cantidad_vendida
        print(f"VENTA: {cantidad_vendida} unidades de {nombre} vendidas.")
        
        # Verificar si se agotó después de la venta
        if inventario[nombre] == 0:
            marcar_agotado(nombre)
    else:
        print(f"ERROR: Solo quedan {cantidad_actual} unidades de {nombre}. Venta no procesada.")

def marcar_agotado(nombre_producto):
    """Añade un producto al conjunto de agotados."""
    nombre = nombre_producto.strip().capitalize()
    
    if nombre in inventario and inventario[nombre] == 0:
        # Añadir al conjunto (si ya está, no hace nada, evitando duplicados)
        productos_agotados.add(nombre) 
        print(f"STOCK: Producto '{nombre}' marcado como AGOTADO.")
    elif nombre in inventario and inventario[nombre] > 0:
        print(f"AVISO: {nombre} aún tiene {inventario[nombre]} unidades. No se marca como agotado.")

def mostrar_inventario():
    """Muestra el inventario actualizado y los productos agotados."""
    print("\n--- Inventario Actualizado ---")
    for producto, cantidad in inventario.items():
        estado = "AGOTADO" if producto in productos_agotados else f"Stock: {cantidad}"
        print(f"{producto}: {estado}")
    
    print("\n--- Productos Agotados (Conjunto) ---")
    if productos_agotados:
        # Mostrar los elementos del conjunto
        print(", ".join(productos_agotados)) 
    else:
        print("No hay productos agotados.")
    print("-------------------------------------\n")

# --- Demostración y Ejecución (para la captura) ---
print("\n### 3. Inventario de Tienda (Diccionario y Conjunto) ###")
mostrar_inventario()
vender_producto("Laptop", 3)
vender_producto("Mouse", 50) # Agotará el stock
vender_producto("Mouse", 1)  # Intento de venta de producto agotado
vender_producto("Teclado", 25) # Agotará el stock
mostrar_inventario()