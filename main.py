from catalogo import precios
from parametros import (obra, consumo, porcentajes, utilidades, tipo_inicial,
                        diametro_inicial, gastos_reales, metros_reales, dias_reales)
from cotizador import calcular_cotizacion
from control_obra import calcular_control


def main():
    cotizacion = calcular_cotizacion(precios, obra, diametro_inicial, consumo,
                                    porcentajes, utilidades[tipo_inicial])
    control = calcular_control(cotizacion, gastos_reales, obra['metros'],
                              obra['dias'], metros_reales, dias_reales)
    for rubro, valor in cotizacion['rubros'].items():
        print(rubro, valor)
    print('Costos directos:', cotizacion['cd'])
    print('Cotizacion total:', cotizacion['total'])
    print('Sobrecosto:', control['sobrecosto'])
    print('Utilidad real:', control['utilidad_real'])


if __name__ == '__main__':
    main()
