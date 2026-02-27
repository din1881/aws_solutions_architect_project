import json
import base64
import boto3
import uuid
import os
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

s3 = boto3.client('s3')
UPLOAD_BUCKET = os.environ['UPLOAD_BUCKET']

def lambda_handler(event, context):
    logger.info("Event received: %s", json.dumps(event))

    try:
        body = json.loads(event['body'])
        image_data = base64.b64decode(body['image'])

        image_id = str(uuid.uuid4()) + ".jpg"

        s3.put_object(
            Bucket=UPLOAD_BUCKET,
            Key=image_id,
            Body=image_data,
            ContentType="image/jpeg"
        )

        return {
            "statusCode": 200,
            "headers": {
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({"image_id": image_id})
        }

    except Exception as e:
        logger.error(str(e))
        return {
            "statusCode": 500,
            "headers": {
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({"error": str(e)})
        }