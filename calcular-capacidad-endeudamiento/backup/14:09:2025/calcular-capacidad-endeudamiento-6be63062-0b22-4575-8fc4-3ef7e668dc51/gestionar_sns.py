import os
import boto3

def enviar_mensaje_sns(resultado):
    try:
        sns_topic_arn = os.environ['SNS_TOPIC_ARN']
    except KeyError as e:
        print(f"Error: Variable de entorno no encontrada: {e}")
        return {
            'statusCode': 500,
            'body': json.dumps('Falta la variable de entorno SNS_TOPIC_ARN')
        }

    sns_client = boto3.client('sns')
        
    subject, message = construir_mensaje(resultado)

    try:
        response = sns_client.publish(
            TopicArn=sns_topic_arn,
            Message=message,
            Subject=subject
        )
        print("Mensaje de SNS publicado con éxito:", response)
    except Exception as e:
        print(f"Error al publicar mensaje de SNS: {e}")

def construir_mensaje(resultado):
    print("Procesando resultado de la solicitud")

    nombres = resultado['nombres']
    apellidos = resultado['apellidos']
    estado_final = resultado['estado_final']
    solicitud_id = resultado['solicitud_id']
    tipo_prestamo = resultado['tipo_prestamo']
    monto = resultado['monto_solicitado']
    plazo = resultado['plazo_solicitado']
    tabla_amortizacion = formatear_tabla_amortizacion(resultado['plan_de_pagos'])
    tasa_interes_mensual = resultado['tasa_interes_mensual']
    
    subject = f"Resultado solicitud {tipo_prestamo}"
    message = (
        f"hola {nombres} {apellidos} se ha {estado_final} la solicitud de prestamo para {tipo_prestamo}\n\n"
        f"Su solicitud se ha {estado_final} con los siguientes detalles:\n\n"
        f"ID de la solicitud: {solicitud_id}\n"
        f"Plazo de la solicitud: {plazo} meses \n"
        f"Monto de la solicitud: ${monto}\n"
        f"Tasa de interes mensual: {tasa_interes_mensual}%\n"
        f"Tipo prestamo: {tipo_prestamo} \n\n"
        f"Tabla de amortizacion: \n {tabla_amortizacion} \n\n"
        "Saludos,\n"
        "Equipo de Notificaciones de CrediYa"
    )
    
    return subject, message

def formatear_tabla_amortizacion(tabla_data):
    """
    Convierte una lista de diccionarios en una cadena de texto con formato de tabla.
    """
    if not tabla_data:
        return "No hay tabla de amortización disponible."

    headers = ["Mes", "Cuota", "Abono Capital", "Intereses", "Saldo Pendiente"]
    col_widths = [5, 12, 16, 11, 19]

    # Crear la línea de encabezados
    header_line = " | ".join(f"{h:<{w}}" for h, w in zip(headers, col_widths))
    
    # Crear la línea divisoria
    separator_line = "-" * len(header_line)
    
    # Construir las filas de la tabla
    rows = [header_line, separator_line]
    for row in tabla_data:
        mes = row.get('mes', '')
        cuota = f"${row.get('cuota_mensual', 0):.2f}"
        abono = f"${row.get('abono_capital', 0):.2f}"
        intereses = f"${row.get('intereses', 0):.2f}"
        saldo = f"${row.get('saldo_pendiente', 0):.2f}"
        
        row_str = " | ".join([
            f"{mes:<{col_widths[0]}}",
            f"{cuota:>{col_widths[1]}}",
            f"{abono:>{col_widths[2]}}",
            f"{intereses:>{col_widths[3]}}",
            f"{saldo:>{col_widths[4]}}"
        ])
        rows.append(row_str)
        
    return "\n".join(rows)
