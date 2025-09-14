import json
from gestionar_sns import enviar_mensaje_sns

def lambda_handler(event, context):
    print("Lambda procesar cambio de estado de solicitud inicia ejecucion")
    results = []
    for record in event['Records']:
        try:
            payload_str = record['body']
            data = json.loads(payload_str)      
            enviar_mensaje_sns(data)
                
        except json.JSONDecodeError as e:
            print(f"Error al parsear el JSON del mensaje: {e}")
            results.append({"status": "error", "message": f"JSON Decode Error: {e}"})
        except KeyError as e:
            print(f"Error de campo faltante en el JSON: {e}")
            results.append({"status": "error", "message": f"Key Error: {e}"})
        except Exception as e:
            print(f"Ocurrió un error inesperado al procesar la solicitud: {e}")
            results.append({"status": "error", "message": f"Unexpected Error: {e}"})
    
    return results
    
    return {
        'statusCode': 200,
        'body': json.dumps('Hello from Lambda!')
    }
