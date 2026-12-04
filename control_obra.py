def calcular_control(cotizacion, gastos, metros, dias, metros_reales, dias_reales):
    filas = []
    # Comparacion por rubro
    for rubro, presupuesto in cotizacion['rubros'].items():
        real = gastos[rubro]
        diferencia = real - presupuesto
        if presupuesto == 0:
            porcentaje = 0 if real == 0 else None
        else:
            porcentaje = diferencia / presupuesto * 100

        if diferencia <= 0:
            semaforo = 'Verde'
        elif porcentaje is None or porcentaje > 10:
            semaforo = 'Rojo'
        else:
            semaforo = 'Amarillo'

        filas.append({'rubro': rubro, 'presupuesto': presupuesto, 'real': real,
                      'diferencia': diferencia, 'porcentaje': porcentaje,
                      'semaforo': semaforo})

    # Los imprevistos cubren primero el sobrecosto
    total_real = sum(gastos.values())
    diferencia_total = total_real - cotizacion['cd']
    sobrecosto = max(0, diferencia_total)
    perdida = max(0, sobrecosto - cotizacion['imprevistos'])
    utilidad_real = cotizacion['utilidad'] - perdida

    # Rendimiento en metros por dia
    planeado = metros / dias
    real = metros_reales / dias_reales
    desviacion = (real - planeado) / planeado * 100 if planeado else None

    return {'filas': filas, 'total_real': total_real, 'diferencia_total': diferencia_total,
            'sobrecosto': sobrecosto, 'perdida': perdida, 'utilidad_real': utilidad_real,
            'rendimiento_planeado': planeado, 'rendimiento_real': real,
            'desviacion': desviacion}
