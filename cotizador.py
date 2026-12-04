def calcular_cotizacion(precios, obra, diametro, consumo, porcentajes, utilidad):
    dias = obra['dias']
    metros = obra['metros']

    # Equipos y desgaste de la broca
    costo_compresor = precios['compresor'] * dias
    costo_perforadora = precios['perforadora'] * dias
    costo_broca = precios['broca'] / obra['vida_util_broca'] * metros
    total_equipos = costo_compresor + costo_perforadora + costo_broca

    # Materiales
    costo_barra = precios['barra_anclaje'] * metros
    costo_cemento = precios['cemento'] * obra['cantidad_cemento']
    costo_platinas = precios['platina_tuerca'] * obra['cantidad_platinas']
    total_materiales = costo_barra + costo_cemento + costo_platinas

    # Mano de obra
    costo_operador = precios['operador'] * obra['operadores'] * dias
    costo_ayudantes = precios['ayudante'] * obra['ayudantes'] * dias
    costo_residente = precios['residente'] * obra['residentes'] * dias
    total_mano_obra = costo_operador + costo_ayudantes + costo_residente

    # Transporte, combustible, alimentacion y diversos
    total_transporte = precios['movilizacion'] * obra['viajes']
    galones = metros * consumo[diametro]
    total_combustible = galones * precios['acpm']
    personas = obra['operadores'] + obra['ayudantes'] + obra['residentes']
    total_alimentacion = precios['alimentacion'] * personas * dias
    total_diversos = precios['peaje'] * obra['peajes']

    rubros = {
        'Equipos': total_equipos,
        'Materiales': total_materiales,
        'Mano de obra': total_mano_obra,
        'Transporte': total_transporte,
        'Combustible': total_combustible,
        'Alimentación e hidratación': total_alimentacion,
        'Diversos': total_diversos
    }

    # AIU e IVA sobre la utilidad
    cd = sum(rubros.values())
    administracion = cd * porcentajes['administracion'] / 100
    imprevistos = cd * porcentajes['imprevistos'] / 100
    utilidad_planeada = cd * utilidad / 100
    iva = utilidad_planeada * porcentajes['iva'] / 100
    total = cd + administracion + imprevistos + utilidad_planeada + iva

    return {'rubros': rubros, 'cd': cd, 'administracion': administracion,
            'imprevistos': imprevistos, 'utilidad': utilidad_planeada,
            'iva': iva, 'total': total, 'galones': galones}
