import boto3

session = boto3.Session(profile_name='Ayushi15')
s3 = session.client('s3')

s3.create_bucket(
    Bucket='ayushi-sdk-demo-12345'
)
print("Bucket Created")