import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('TrafficData')

def lambda_handler(event, context):
    for record in event['Records']:
        data = json.loads(record['body'])

        table.put_item(Item=data)

    return {
        "statusCode": 200,
        "body": json.dumps("Stored successfully")
    }