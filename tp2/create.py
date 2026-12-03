import boto3

REGION = "eu-west-3"
PROFILE = "esgi"
BUCKET_NAME = "esgi-paris-al-m2-iac-agodard-tp2"

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")

bucket = s3.create_bucket(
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