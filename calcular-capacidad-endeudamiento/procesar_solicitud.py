

def gestionar_solicitud(data):
    """
    Contiene la lógica de negocio para procesar una solicitud de préstamo.
    Retorna un diccionario con el resultado del procesamiento.
    """
    solicitud_id = data.get('solicitudId')
    tipo_prestamo = data.get('tipoPrestamo')
    nombres = data.get('nombres')
    apellidos = data.get('apellidos')
    monto = data.get('monto')
    plazo = data.get('plazo')
    salario_base = data.get('salarioBase')
    tasa_interes_mensual_nuevo = data.get('tasaInteresMensual')
    solicitudes_activas = data.get('solicitudes', [])
    
    if any(val is None for val in [monto, plazo, salario_base, tasa_interes_mensual_nuevo]):
        return {"status": "error", "message": "Campos requeridos faltantes"}
    
    deuda_mensual_actual = 0.0
    for solicitud in solicitudes_activas:
        p = solicitud.get('monto')
        n = solicitud.get('plazo')
        i = solicitud.get('tasaInteres') / 100.0
        cuota_mensual = p * (i * (1 + i)**n) / ((1 + i)**n - 1)
        deuda_mensual_actual += cuota_mensual

    capacidad_endeudamiento_maxima = salario_base * 0.35
    capacidad_disponible = capacidad_endeudamiento_maxima - deuda_mensual_actual
    
    i_nuevo = tasa_interes_mensual_nuevo / 100.0
    cuota_prestamo_nuevo = monto * (i_nuevo * (1 + i_nuevo)**plazo) / ((1 + i_nuevo)**plazo - 1)
    
    estado_final = ""
    if cuota_prestamo_nuevo <= capacidad_disponible:
        if monto > salario_base * 5:
            estado_final = "REVISION MANUAL"
        else:
            estado_final = "APROBADO"
    else:
        estado_final = "RECHAZADO"

    result = {
        "estado_final": estado_final,
        "monto_solicitado": monto,
        "plazo_solicitado": plazo,
        "solicitud_id": solicitud_id,
        "tipo_prestamo": tipo_prestamo,
        "nombres": nombres,
        "apellidos" : apellidos,
        "tasa_interes_mensual" : tasa_interes_mensual_nuevo,
    }

    if estado_final == "APROBADO":
        tabla_amortizacion = calcular_tabla_amortizacion(monto, plazo, tasa_interes_mensual_nuevo)
        result["plan_de_pagos"] = tabla_amortizacion
    
    return result


def calcular_tabla_amortizacion(monto, plazo, tasa_interes_mensual):
    """
    Calcula la tabla de amortización.
    Retorna una lista de diccionarios, cada uno representando una cuota.
    """
    cuotas = []
    i = tasa_interes_mensual / 100.0
    pago_mensual = monto * (i * (1 + i)**plazo) / ((1 + i)**plazo - 1)
    
    saldo_pendiente = monto
    for mes in range(1, plazo + 1):
        interes_pagado = saldo_pendiente * i
        abono_capital = pago_mensual - interes_pagado
        saldo_pendiente -= abono_capital
        
        cuotas.append({
            "mes": mes,
            "cuota_mensual": round(pago_mensual, 2),
            "abono_capital": round(abono_capital, 2),
            "intereses": round(interes_pagado, 2),
            "saldo_pendiente": round(saldo_pendiente, 2)
        })
    return cuotas