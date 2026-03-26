# Módulo inicial de procesamiento de ventas

def procesar(datos):
    # Esta función hace muchas cosas a la vez
    resultado = []

    for item in datos:
        # Comprobar si es una venta válida
        if item['tipo'] == "venta" and item['monto'] > 0 and item['estado'] == "completado":

            # Aplicar descuento
            if item['monto'] > 1000 or (item['cliente_tipo'] == "VIP" and item['monto'] > 500):
                final = item['monto'] * 0.9
            else:
                final = item['monto']

            texto = "Cliente: " + item['nombre'] + " - Total: " + str(final)
            resultado.append(texto)

            print("Procesando registro de:", item['nombre'])

        # Lógica de devoluciones mezclada
        elif item['tipo'] == "devolucion" and item['monto'] > 0:
            final = item['monto'] * -1
            texto = "Cliente: " + item['nombre'] + " - Retorno: " + str(final)
            resultado.append(texto)

            print("Procesando registro de:", item['nombre'])

    return resultado


# Datos de prueba
datos_sucios = [
    {'tipo': "venta", 'monto': 1200, 'estado': "completado", 'cliente_tipo': "estandar", 'nombre': 'Juan'},
    {'tipo': "venta", 'monto': 600, 'estado': "completado", 'cliente_tipo': "VIP", 'nombre': 'Ana'},
    {'tipo': "devolucion", 'monto': 50, 'estado': "completado", 'cliente_tipo': "estandar", 'nombre': 'Pedro'}
]

print(procesar(datos_sucios))