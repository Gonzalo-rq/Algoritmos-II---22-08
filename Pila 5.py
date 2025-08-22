pilaFia = []
pilaFia2 = []

# Ingresar 20 nombres
for i in range(3):
    nombre = input(f"Ingrese el nombre {i+1}: ")
    pilaFia.append(nombre)

print("\nLista original:", pilaFia)

# Clonar para usar una como pila (LIFO) y otra como cola (FIFO)
pilaFia2 = pilaFia.copy()

# LIFO: eliminar el último ingresado
ultimo = pilaFia.pop()
print(f"\nLIFO -> eliminado el último ingresado: {ultimo}")
print("Estado tras LIFO:", pilaFia)

# FIFO: eliminar el primero ingresado
primero = pilaFia2.pop(0)
print(f"\nFIFO -> eliminado el primero ingresado: {primero}")
print("Estado tras FIFO:", pilaFia2)