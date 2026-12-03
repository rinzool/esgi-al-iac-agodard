import logging
import boto3
from botocore.exceptions import ClientError
import os

REGION = "eu-west-3"
PROFILE = "esgi"
BUCKET_NAME = "esgi-paris-al-m2-iac-agodard-tp2"

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")

def upload_file(file_name, bucket, object_name=None):

    if object_name is None:
        object_name = os.path.abspath("./tp2/source_code/" + file_name)

    try:
        s3.upload_file(file_name, bucket, object_name)
    except ClientError as e:
        logging.error(e)
        return False
    return True

try:
    bucket = s3.head_bucket(Bucket=BUCKET_NAME)
except ClientError:
    print(f"Bucket {BUCKET_NAME} does not exist. Creating it...")
    s3.create_bucket(
        Bucket=BUCKET_NAME,
        CreateBucketConfiguration={
            'LocationConstraint': REGION,
            'Tags': [
                {
                    'Key': 'school',
                    'Value': 'esgi'
                },
                {
                    'Key': 'promotion',
                    'Value': 'al-m2'
                },
                {
                    'Key': 'user',
                    'Value': 'AGodard'
                }
            ]
    })

upload_file(os.path.abspath("./tp2/source_code/source_code_paris.zip"), BUCKET_NAME, "source_code_paris.zip")

