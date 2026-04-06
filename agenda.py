
def buscar_contacto(nombre):
    resultado = [c for c in contactos if nombre in c['nombre']]
    return resultado
