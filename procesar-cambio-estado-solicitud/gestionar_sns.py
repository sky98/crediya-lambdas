import os
import boto3

def enviar_mensaje_sns(msj):
    try:
        sns_topic_arn = os.environ['SNS_TOPIC_ARN']
    except KeyError as e:
        print(f"Error: Variable de entorno no encontrada: {e}")
        return {
            'statusCode': 500,
            'body': json.dumps('Falta la variable de entorno SNS_TOPIC_ARN')
        }

    sns_client = boto3.client('sns')
        
    subject, message = construir_mensaje(msj)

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
    print(f"Construyendo resultado de la solicitud : {resultado}")

    solicitud_id = resultado['solicitudId']
    tipo_prestamo = resultado['tipoPrestamo']
    monto = resultado['monto']
    plazo = resultado['plazo']
    estado = resultado['estado']
    
    subject = f"Resultado solicitud {solicitud_id}"
    message = (
        f"Se ha {estado} una solicitud con los siguientes detalles : \n\n"
        f"ID de la solicitud: {solicitud_id}\n"
        f"Plazo de la solicitud: {plazo} meses \n"
        f"Monto de la solicitud: ${monto}\n"
        f"Tipo prestamo: {tipo_prestamo} \n\n"
        "Saludos,\n"
        "Equipo de Notificaciones de CrediYa"
    )
    
    return subject, message
