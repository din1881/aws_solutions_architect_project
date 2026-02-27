import boto3
import os
import io
from PIL import Image

s3 = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')

OUTPUT_BUCKET = os.environ['OUTPUT_BUCKET']
TABLE_NAME = os.environ['TABLE_NAME']

def lambda_handler(event, context):
    for record in event['Records']:
        bucket = record['s3']['bucket']['name']
        key = record['s3']['object']['key']

        response = s3.get_object(Bucket=bucket, Key=key)
        image_content = response['Body'].read()

        image = Image.open(io.BytesIO(image_content))
        if image.mode in ("RGBA", "P"):
            image = image.convert("RGB")

        image = image.resize((300, 300))

        buffer = io.BytesIO()
        image.save(buffer, format="JPEG")

        processed_key = "processed-" + key

        s3.put_object(
            Bucket=OUTPUT_BUCKET,
            Key=processed_key,
            Body=buffer.getvalue(),
            ContentType="image/jpeg"
        )

        table = dynamodb.Table(TABLE_NAME)
        table.put_item(
            Item={"image_id": key, "processed_image": processed_key})