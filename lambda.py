import json
import boto3
import time
import uuid

# SNS
sns = boto3.client('sns')

TOPIC_ARN = 'arn:aws:sns:us-east-XXXXXXXXX'

# DynamoDB
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('SOC')

# Blacklist
BLACKLIST = {
    "192.168.1.10",
    "10.0.0.5"
}

def lambda_handler(event, context):

    print("RAW EVENT:", event)

    if not isinstance(event, dict):
        return {
            "statusCode": 400,
            "body": json.dumps({"error": "Invalid event format"})
        }

    ip = event.get("ip", "unknown").strip()

    # Analyse risque
    if ip in BLACKLIST:

        risk = "HIGH"

        print("🚨 HIGH RISK DETECTED")

        sns.publish(
            TopicArn=TOPIC_ARN,
            Subject='SOC ALERT - HIGH RISK DETECTED',
            Message=f'High risk IP detected: {ip}'
        )

    else:
        risk = "LOW"

    event_id = str(uuid.uuid4())
    timestamp = int(time.time())

    item = {
        "event_id": event_id,
        "ip": ip,
        "risk": risk,
        "timestamp": timestamp,
        "source": "lambda-soc"
    }

    print("ITEM TO SAVE:", item)

    try:
        table.put_item(Item=item)
    except Exception as e:
        print("DynamoDB ERROR:", str(e))
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "event saved",
            "event_id": event_id,
            "ip": ip,
            "risk": risk,
            "timestamp": timestamp
        })
    }