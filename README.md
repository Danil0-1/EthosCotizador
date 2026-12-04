# EthosCotizador

Sistema de cotización y control de costos para una obra de perforación. Desarrollado en Python con una interfaz local en Streamlit.

## Ejecución

Desde la carpeta del proyecto, en PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

Para probar los cálculos sin interfaz:

```powershell
python main.py
python -m unittest -v
```

## Organización

- `catalogo.py`: precios unitarios.
- `parametros.py`: datos iniciales, consumos, porcentajes y gastos reales.
- `cotizador.py`: costos directos, AIU e IVA.
- `control_obra.py`: desviaciones, semáforo, utilidad y rendimiento.
- `app.py`: interfaz y edición de datos durante la sesión.
- `main.py`: ejecución de ejemplo en consola.
- `test_calculos.py`: pruebas del caso y cambio de diámetro.

## Caso inicial

Costos directos: $20.281.000. Cotización: $26.219.276,80. Gasto real: $21.412.000. Sobrecosto: $1.131.000. Utilidad real: $2.316.770.

## Alcance

Prototipo local de una actividad. Los cambios de interfaz no se guardan en disco; los valores iniciales se editan en los módulos de datos. El control usa el presupuesto activo. Se asume un metro de barra por metro perforado y la misma tarifa de desgaste de broca para los diámetros, pues el caso solo proporciona precio de broca de 4 pulgadas. Si no hay presupuesto y existe gasto, se muestra desviación no aplicable y estado rojo. Los cálculos usan números de Python y se muestran con dos decimales.

## Publicación gratuita en GitHub Pages

Subir los archivos de esta carpeta a un repositorio público. En Settings > Pages elegir Deploy from a branch, main y / (root). La versión estática usa index.html, estilos.css, calculos.js y web.js. Python permanece disponible para ejecución local. Los datos web se guardan en localStorage, no se comparten entre usuarios. El cambio de diámetro modifica el consumo; el catálogo solo incluye una broca de referencia.
