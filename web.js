const inicial = {
  "precios": {
    "compresor": 450000,
    "perforadora": 350000,
    "broca": 2400000,
    "barra_anclaje": 38000,
    "cemento": 34000,
    "platina_tuerca": 45000,
    "operador": 180000,
    "ayudante": 95000,
    "residente": 250000,
    "movilizacion": 800000,
    "acpm": 16500,
    "alimentacion": 28000,
    "peaje": 18000
  },
  "obra": {
    "dias": 6,
    "metros": 120,
    "vida_util_broca": 1000,
    "cantidad_cemento": 60,
    "cantidad_platinas": 20,
    "operadores": 1,
    "ayudantes": 3,
    "residentes": 1,
    "viajes": 2,
    "peajes": 4
  },
  "consumo": {
    "3": 0.3,
    "4": 0.45,
    "6": 0.7
  },
  "tasas": {
    "administracion": 10,
    "imprevistos": 5,
    "iva": 19,
    "utilidad": 12
  },
  "diametro": "4",
  "tipo": "materiales",
  "gastos": {
    "Equipos": 5500000,
    "Materiales": 7350000,
    "Mano de obra": 4850000,
    "Transporte": 1600000,
    "Combustible": 1060000,
    "Alimentación e hidratación": 980000,
    "Diversos": 72000
  },
  "real": {
    "metros": 120,
    "dias": 7
  }
};
// Datos editables y persistencia local del navegador.
let datos = structuredClone(inicial);
try { const guardado = localStorage.getItem('ethos-v1'); if(guardado) datos=JSON.parse(guardado); } catch(e) {}
const $ = id => document.getElementById(id);
const moneda = n => n.toLocaleString('es-CO',{style:'currency',currency:'COP',minimumFractionDigits:0,maximumFractionDigits:2});
const numero = n => n===null?'No aplica':n.toLocaleString('es-CO',{maximumFractionDigits:2});
function guardar(){try{localStorage.setItem('ethos-v1',JSON.stringify(datos));}catch(e){}}
function campo(id,obj,clave,nombre,min=0,step=1){
    const label=document.createElement('label'); label.textContent=nombre;
    const input=document.createElement('input'); input.type='number'; input.min=min; input.step=step; input.value=obj[clave];
    input.addEventListener('change',()=>{if(!input.checkValidity()||input.value===''){input.value=obj[clave];return;}obj[clave]=Number(input.value);actualizar();});
    label.append(input); $(id).append(label);
}
function selector(id,nombre,opciones,clave,accion){
    const label=document.createElement('label');label.textContent=nombre;
    const select=document.createElement('select');
    for(const [valor,texto] of Object.entries(opciones)){const op=document.createElement('option');op.value=valor;op.textContent=texto;select.append(op);}
    select.value=datos[clave];select.onchange=()=>{datos[clave]=select.value;if(accion)accion();actualizar();};label.append(select);$(id).append(label);
}
function construir(){
    for(const id of ['datos','recursos','tasas','ejecucion','gastos','precios','consumos']) $(id).replaceChildren();
    campo('datos',datos.obra,'metros','Metros de perforación',0,0.01);campo('datos',datos.obra,'dias','Días previstos',1);
    selector('datos','Diámetro',{'3':'3 pulgadas','4':'4 pulgadas','6':'6 pulgadas'},'diametro');
    selector('datos','Tipo de proyecto',{mano:'Construcción solo mano de obra',materiales:'Construcción con materiales',consultoria:'Consultoría'},'tipo',()=>{datos.tasas.utilidad={mano:30,materiales:12,consultoria:20}[datos.tipo];construir();});
    const recursos={vida_util_broca:'Vida útil broca (m)',cantidad_cemento:'Cemento (bultos)',cantidad_platinas:'Platinas (unidades)',operadores:'Operadores',ayudantes:'Ayudantes',residentes:'Residentes',viajes:'Viajes de movilización',peajes:'Pasos por peaje'};
    for(const [k,v] of Object.entries(recursos))campo('recursos',datos.obra,k,v,k==='vida_util_broca'?1:0);
    for(const [k,v] of Object.entries({administracion:'Administración (%)',imprevistos:'Imprevistos (%)',utilidad:'Utilidad (%)',iva:'IVA sobre utilidad (%)'}))campo('tasas',datos.tasas,k,v,0,0.01);
    campo('ejecucion',datos.real,'metros','Metros ejecutados',0,0.01);campo('ejecucion',datos.real,'dias','Días reales',1);
    for(const k of Object.keys(datos.gastos))campo('gastos',datos.gastos,k,0,0.01);
    const nombres={compresor:'Compresor / día',perforadora:'Perforadora / día',broca:'Broca 4 pulgadas / unidad',barra_anclaje:'Barra de anclaje / m',cemento:'Cemento / bulto',platina_tuerca:'Platina y tuerca / unidad',operador:'Operador / día',ayudante:'Ayudante / día',residente:'Residente / día',movilizacion:'Movilización / viaje',acpm:'ACPM / galón',alimentacion:'Alimentación / persona-día',peaje:'Peaje / paso'};
    for(const [k,v] of Object.entries(nombres))campo('precios',datos.precios,k,v,0,0.01);
    for(const k of Object.keys(datos.consumo))campo('consumos',datos.consumo,k+'',k+' pulgadas',0,0.01);
}
function linea(nombre,valor,total=false){return `<div class="linea ${total?'total':''}"><span>${nombre}</span><span>${valor}</span></div>`;}
function actualizar(){
    const c=cotizar(datos.precios,datos.obra,datos.consumo,datos.tasas,datos.diametro);
    $('rubros').innerHTML=Object.entries(c.rubros).map(([k,v])=>`<tr><td>${k}</td><td>${moneda(v)}</td></tr>`).join('');
    $('resumen').innerHTML=linea('Consumo de ACPM',numero(c.galones)+' gal')+[['Costos directos',c.cd],['Administración',c.administracion],['Imprevistos',c.imprevistos],['Utilidad',c.utilidad],['IVA',c.iva],['Total cotización',c.total]].map(([k,v],i)=>linea(k,moneda(v),i===5)).join('');
    const r=controlar(c,datos.gastos,datos.obra,datos.real);
    $('comparacion').innerHTML=r.filas.map(f=>`<tr><td>${f.rubro}</td><td>${moneda(f.presupuesto)}</td><td>${moneda(f.valor)}</td><td>${moneda(f.diferencia)}</td><td>${numero(f.porcentaje)}${f.porcentaje===null?'':'%'}</td><td><span class="estado ${f.estado}">${f.estado}</span></td></tr>`).join('');
    $('indicadores').innerHTML=[['Total real',r.totalReal],['Diferencia total',r.totalReal-c.cd],['Sobrecosto',r.sobrecosto],['Utilidad afectada',r.perdida],['Utilidad real',r.utilidadReal]].map(([k,v],i)=>linea(k,moneda(v),i===4)).join('')+linea('Rendimiento previsto',numero(r.planeado)+' m/día')+linea('Rendimiento real',numero(r.rendimiento)+' m/día')+linea('Desviación de rendimiento',numero(r.desviacion)+(r.desviacion===null?'':'%'));
    guardar();
}
document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{document.querySelectorAll('main section').forEach(s=>s.hidden=s.id!==b.dataset.page);document.querySelectorAll('nav button').forEach(n=>n.classList.toggle('activo',n===b));});
$('restaurar').onclick=()=>{datos=structuredClone(inicial);construir();actualizar();};
construir();actualizar();
