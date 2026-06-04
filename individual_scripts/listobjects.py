import boto3

session = boto3.Session(profile_name='Ayushi15')
s3 = session.client('s3')

response = s3.list_objects_v2(
    Bucket='ayushi-sdk-demo-12345'
)

for obj in response.get('Contents', []):
    print(obj['Key'])