#Anas Lechham Bernia


procesar_ventas(registro):
    """
    Procesa un registro de venta válido.
    Aplica descuentos si el cliente es VIP o el monto es alto.
    Devuelve una línea de resultado formateada.
    """
    monto = registro['monto']
    cliente_tipo = registro['cliente_tipo']
    nombre = registro['nombre']
    
    # Aplicar descuento (ejemplo)
    if monto > 1000 or (cliente_tipo.upper() == 'VIP' and monto > 500):
        monto *= 0.9  # 10% de descuento
    
    return f"Cliente: {nombre} - Total: {monto}"


def procesar_devoluciones(registro):
    """
    Procesa un registro de devolución.
    Convierte el monto a negativo y formatea la línea de resultado.
    """
    monto = -registro['monto']
    nombre = registro['nombre']
    return f"Cliente: {nombre} - Retorno: {monto}"


def procesar_registros(datos):
    """
    Función principal que procesa todos los registros de ventas y devoluciones.
    """
    resultados = []
    for registro in datos:
        tipo = registro['tipo'].lower()
        estado = registro['estado'].lower()
        if estado != 'completado':
            continue  # Ignorar registros incompletos
        if tipo == 'venta' and registro['monto'] > 0:
            resultados.append(procesar_ventas(registro))
        elif tipo == 'devolucion' and registro['monto'] > 0:
            resultados.append(procesar_devoluciones(registro))
    return resultados


datos_sucios = [
    {'tipo': "venta", 'monto': 1200, 'estado': 'completado', 'cliente_tipo': 'estándar', 'nombre': 'Juan'},
    {'tipo': 'venta', 'monto': 600, 'estado': 'completado', 'cliente_tipo': 'VIP', 'nombre': 'Ana'},
    {'tipo': "devolucion", 'monto': 50, 'estado': 'completado', 'cliente_tipo': 'estándar', 'nombre': 'Pedro'}
]

print(procesar_registros(datos_sucios))