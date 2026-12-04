import streamlit as st
from catalogo import precios
from parametros import (obra, consumo, porcentajes, utilidades, tipo_inicial,
                        diametro_inicial, gastos_reales, metros_reales, dias_reales)
from cotizador import calcular_cotizacion
from control_obra import calcular_control


def moneda(valor):
    return '$' + f'{valor:,.2f}'.replace(',', '_').replace('.', ',').replace('_', '.')


def porcentaje(valor):
    return 'No aplica' if valor is None else f'{valor:.2f}%'


st.set_page_config(page_title='Ethos | Control de obra', layout='wide')
st.markdown('''<style>
.block-container {max-width: 1180px; padding-top: 2.5rem; padding-bottom: 3rem;}
[data-testid="stSidebar"] {border-right: 1px solid #dce3eb;}
[data-testid="stMetric"] {border-bottom: 2px solid #dce3eb; padding: 12px 0;}
[data-testid="stMetricValue"] {font-size: 1.65rem;}
h1 {letter-spacing: -0.035em;}
h2, h3 {letter-spacing: -0.015em;}
</style>''', unsafe_allow_html=True)

# Los datos se conservan al cambiar de sección.
if 'datos' not in st.session_state:
    st.session_state.datos = obra.copy()
    st.session_state.precios = precios.copy()
    st.session_state.tasas = porcentajes.copy()
    st.session_state.utilidades = utilidades.copy()
    st.session_state.diametro = diametro_inicial
    st.session_state.tipo = tipo_inicial
    st.session_state.gastos = gastos_reales.copy()
    st.session_state.metros_real = metros_reales
    st.session_state.dias_real = dias_reales

s = st.session_state
with st.sidebar:
    st.title('Ethos / Obra')
    st.caption('Gestión de costos')
    pagina = st.radio('Módulos', ['Cotizador', 'Control de obra', 'Catálogo de precios'])
    st.divider()
    st.caption('Proyecto de perforación y anclajes')
    st.write(f'{s.datos["metros"]} m · {s.datos["dias"]} días previstos')
    st.caption('Moneda: COP')
    st.caption('Los cambios se conservan durante la sesión.')

st.caption('GESTIÓN DE OBRA  /  ' + pagina.upper())
st.title(pagina)

if pagina == 'Cotizador':
    st.write('Configura los recursos y consulta el presupuesto de la actividad.')
    st.subheader('Datos del proyecto')
    a, b, c = st.columns(3)
    s.datos['metros'] = a.number_input('Metros a perforar', min_value=0, value=s.datos['metros'])
    s.datos['dias'] = b.number_input('Días previstos', min_value=1, value=s.datos['dias'])
    s.diametro = c.selectbox('Diámetro (pulgadas)', list(consumo), index=list(consumo).index(s.diametro))
    s.tipo = st.selectbox('Tipo de proyecto', list(utilidades), index=list(utilidades).index(s.tipo))
    etiquetas = {'vida_util_broca': 'Vida útil de la broca (m)', 'cantidad_cemento': 'Bultos de cemento',
                 'cantidad_platinas': 'Platinas y tuercas', 'operadores': 'Operadores',
                 'ayudantes': 'Ayudantes', 'residentes': 'Residentes', 'viajes': 'Viajes', 'peajes': 'Peajes'}
    with st.expander('Cantidades y recursos'):
        columnas = st.columns(2)
        for i, (clave, etiqueta) in enumerate(etiquetas.items()):
            s.datos[clave] = columnas[i % 2].number_input(etiqueta, min_value=1 if clave == 'vida_util_broca' else 0,
                                                         value=s.datos[clave], key='obra_' + clave)
    with st.expander('Administración, imprevistos, utilidad e IVA'):
        a, b, c, d = st.columns(4)
        s.tasas['administracion'] = a.number_input('Administración (%)', min_value=0.0, value=float(s.tasas['administracion']))
        s.tasas['imprevistos'] = b.number_input('Imprevistos (%)', min_value=0.0, value=float(s.tasas['imprevistos']))
        s.utilidades[s.tipo] = c.number_input('Utilidad (%)', min_value=0.0, value=float(s.utilidades[s.tipo]), key='u_' + s.tipo)
        s.tasas['iva'] = d.number_input('IVA sobre utilidad (%)', min_value=0.0, value=float(s.tasas['iva']))

elif pagina == 'Catálogo de precios':
    st.write('Actualiza los precios unitarios desde una sola fuente. El presupuesto se recalcula con estos valores.')
    grupos = {'Equipos': [('compresor', 'Compresor / día'), ('perforadora', 'Perforadora / día'), ('broca', 'Broca / unidad')],
              'Materiales': [('barra_anclaje', 'Barra de anclaje / metro'), ('cemento', 'Cemento / bulto'), ('platina_tuerca', 'Platina y tuerca / unidad')],
              'Mano de obra': [('operador', 'Operador / día'), ('ayudante', 'Ayudante / día'), ('residente', 'Residente / día')],
              'Otros recursos': [('movilizacion', 'Movilización / viaje'), ('acpm', 'ACPM / galón'), ('alimentacion', 'Alimentación / persona-día'), ('peaje', 'Peaje / paso')]}
    for grupo, items in grupos.items():
        st.subheader(grupo)
        columnas = st.columns(3)
        for i, (clave, etiqueta) in enumerate(items):
            s.precios[clave] = columnas[i % 3].number_input(etiqueta, min_value=0, value=s.precios[clave], step=1000, key='precio_' + clave)

# La interfaz utiliza las mismas funciones que la ejecución por consola.
cotizacion = calcular_cotizacion(s.precios, s.datos, s.diametro, consumo, s.tasas, s.utilidades[s.tipo])

if pagina == 'Cotizador':
    st.divider()
    a, b, c = st.columns(3)
    a.metric('Costos directos', moneda(cotizacion['cd']))
    b.metric('Utilidad prevista', moneda(cotizacion['utilidad']))
    c.metric('Total cotización', moneda(cotizacion['total']))
    izquierda, derecha = st.columns([3, 2])
    with izquierda:
        st.subheader('Presupuesto por rubro')
        st.dataframe([{'Rubro': r, 'Presupuesto (COP)': moneda(v)} for r, v in cotizacion['rubros'].items()], hide_index=True, use_container_width=True, height=285)
        st.caption(f"Consumo de combustible: {cotizacion['galones']:.2f} galones")
    with derecha:
        st.subheader('Resumen financiero')
        st.dataframe([{'Concepto': n, 'Valor (COP)': moneda(cotizacion[k])} for n, k in [('Costos directos', 'cd'), ('Administración', 'administracion'), ('Imprevistos', 'imprevistos'), ('Utilidad', 'utilidad'), ('IVA', 'iva'), ('Total', 'total')]], hide_index=True, use_container_width=True, height=250)

elif pagina == 'Control de obra':
    st.write('Compara los gastos registrados con el presupuesto activo.')
    with st.expander('Editar gastos reales'):
        columnas = st.columns(2)
        for i, rubro in enumerate(s.gastos):
            s.gastos[rubro] = columnas[i % 2].number_input(rubro, min_value=0, value=s.gastos[rubro], step=1000, key='real_' + rubro)
    a, b = st.columns(2)
    s.metros_real = a.number_input('Metros ejecutados', min_value=0, value=s.metros_real)
    s.dias_real = b.number_input('Días ejecutados', min_value=1, value=s.dias_real)
    control = calcular_control(cotizacion, s.gastos, s.datos['metros'], s.datos['dias'], s.metros_real, s.dias_real)
    a, b, c = st.columns(3)
    a.metric('Gasto real', moneda(control['total_real']))
    b.metric('Sobrecosto', moneda(control['sobrecosto']))
    c.metric('Utilidad real', moneda(control['utilidad_real']))
    st.subheader('Desviaciones por rubro')
    import pandas as pd
    tabla = pd.DataFrame([{'Rubro': f['rubro'], 'Presupuesto': moneda(f['presupuesto']), 'Real': moneda(f['real']), 'Diferencia': moneda(f['diferencia']), 'Desviación': porcentaje(f['porcentaje']), 'Estado': f['semaforo']} for f in control['filas']])
    colores = {'Verde': '#dcefe4', 'Amarillo': '#fff0c2', 'Rojo': '#f9dada'}
    st.dataframe(tabla.style.map(lambda v: 'background-color: ' + colores[v] + '; color: #202c38', subset=['Estado']), hide_index=True, use_container_width=True, height=285)
    st.caption('Verde: hasta 0 %. Amarillo: mayor a 0 % y hasta 10 %. Rojo: superior a 10 % o gasto sin presupuesto.')
    st.write('Utilidad perdida:', moneda(control['perdida']))
    st.divider()
    st.subheader('Rendimiento de la obra')
    a, b, c = st.columns(3)
    a.metric('Planeado (m/día)', f"{control['rendimiento_planeado']:.2f}")
    b.metric('Real (m/día)', f"{control['rendimiento_real']:.2f}")
    c.metric('Desviación', porcentaje(control['desviacion']))
else:
    st.divider()
    st.metric('Cotización con precios actuales', moneda(cotizacion['total']))
