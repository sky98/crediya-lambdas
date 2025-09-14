import os
import json
import boto3

def enviar_mensaje_sqs(resultado_solicitud):
    sqs_client = boto3.client('sqs')
    sqs_queue = os.environ.get('SQS_QUEUE_URL')
    
    mensaje_payload = {
        'solicitudId': resultado_solicitud['solicitud_id'],
        'estado': resultado_solicitud['estado_final']
    }
    
    try:
        response = sqs_client.send_message(
            QueueUrl=sqs_queue,
            MessageBody=json.dumps(mensaje_payload)
        )
        
        print(f"Mensaje enviado a SQS. ID del mensaje: {response.get('MessageId')}")
        
        return {
            'statusCode': 200,
            'body': json.dumps('Mensaje enviado exitosamente!')
        }
        
    except Exception as e:
        print(f"Error al enviar el mensaje a SQS: {e}")
        return {
            'statusCode': 500,
            'body': json.dumps('Error al enviar el mensaje.')
        }
