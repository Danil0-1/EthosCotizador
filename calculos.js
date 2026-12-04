// Lógica de negocio equivalente a cotizador.py y control_obra.py.
function cotizar(p, o, consumo, tasas, diametro) {
    const dias = o.dias, metros = o.metros;
    const galones = metros * consumo[diametro];
    const personas = o.operadores + o.ayudantes + o.residentes;
    const rubros = {
        'Equipos': p.compresor*dias + p.perforadora*dias + p.broca/o.vida_util_broca*metros,
        'Materiales': p.barra_anclaje*metros + p.cemento*o.cantidad_cemento + p.platina_tuerca*o.cantidad_platinas,
        'Mano de obra': (p.operador*o.operadores + p.ayudante*o.ayudantes + p.residente*o.residentes)*dias,
        'Transporte': p.movilizacion*o.viajes,
        'Combustible': galones*p.acpm,
        'Alimentación e hidratación': p.alimentacion*personas*dias,
        'Diversos': p.peaje*o.peajes
    };
    const cd = Object.values(rubros).reduce((a,b)=>a+b,0);
    const administracion = cd*tasas.administracion/100;
    const imprevistos = cd*tasas.imprevistos/100;
    const utilidad = cd*tasas.utilidad/100;
    const iva = utilidad*tasas.iva/100;
    return {rubros,cd,administracion,imprevistos,utilidad,iva,galones,total:cd+administracion+imprevistos+utilidad+iva};
}
function controlar(c, gastos, obra, real) {
    const filas = Object.entries(c.rubros).map(([rubro,presupuesto])=>{
        const valor = gastos[rubro], diferencia = valor-presupuesto;
        const porcentaje = presupuesto ? diferencia/presupuesto*100 : valor ? null : 0;
        const estado = diferencia<=0 ? 'Verde' : porcentaje===null || porcentaje>10 ? 'Rojo' : 'Amarillo';
        return {rubro,presupuesto,valor,diferencia,porcentaje,estado};
    });
    const totalReal = Object.values(gastos).reduce((a,b)=>a+b,0);
    const sobrecosto = Math.max(0,totalReal-c.cd);
    const perdida = Math.max(0,sobrecosto-c.imprevistos);
    const planeado = obra.metros/obra.dias, rendimiento = real.metros/real.dias;
    return {filas,totalReal,sobrecosto,perdida,utilidadReal:c.utilidad-perdida,planeado,rendimiento,desviacion:planeado?(rendimiento-planeado)/planeado*100:null};
}
if(typeof module !== 'undefined') module.exports={cotizar,controlar};
