import logging
import boto3
from botocore.exceptions import ClientError
import os

REGION = "eu-west-3"
PROFILE = "esgi"
BUCKET_NAME = "esgi-paris-al-m2-iac-agodard-tp2"
FUNCTION_NAME = "EsgiAlM2AGodardTp2Paris"
RUNTIME = "python3.13"
ROLE_ARN = "arn:aws:iam::815270442346:role/EsgiAlM2LambdaAGodardParis"

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")
lambda_client = session.client("lambda")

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


lambda_client.create_function(
    FunctionName=FUNCTION_NAME,
    Runtime=RUNTIME,
    Role=ROLE_ARN,
    Handler="lambda_function.lambda_handler",
    Code={
        'S3Bucket': BUCKET_NAME,
        'S3Key': "source_code_paris.zip"
    },
    Tags=
        {
            'school': 'esgi',
            'promotion': 'al-m2',
            'user': 'AGodard'
        }
)