import argparse
import json
import logging
import os

import boto3
from botocore.exceptions import ClientError

PROFILE = "esgi"
RUNTIME = "python3.13"
TAGS = {"school": "esgi", "promotion": "al-m2", "user": "AGodard"}

parser = argparse.ArgumentParser()
parser.add_argument("config", help="Fichier JSON de configuration")
args = parser.parse_args()

with open(args.config) as f:
    config = json.load(f)

REGION = config["region"]
BUCKET_NAME = config["bucket_name"]
FILE_NAME = config["file_name"]

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")
lambda_client = session.client("lambda")

try:
    s3.head_bucket(Bucket=BUCKET_NAME)
except ClientError:
    print(f"Bucket {BUCKET_NAME} does not exist. Creating it...")
    s3.create_bucket(
        Bucket=BUCKET_NAME,
        CreateBucketConfiguration={
            "LocationConstraint": REGION,
            "Tags": [{"Key": k, "Value": v} for k, v in TAGS.items()],
        },
    )

try:
    s3.upload_file(os.path.join("./tp2/source_code", FILE_NAME), BUCKET_NAME, FILE_NAME)
except ClientError as e:
    logging.error(e)
    raise SystemExit(1)

lambda_client.create_function(
    FunctionName=config["functionName"],
    Runtime=RUNTIME,
    Role=config["role"],
    Handler="lambda_function.lambda_handler",
    Code={"S3Bucket": BUCKET_NAME, "S3Key": FILE_NAME},
    Tags=TAGS,
)