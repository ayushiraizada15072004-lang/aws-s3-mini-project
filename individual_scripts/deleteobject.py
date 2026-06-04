import boto3

session = boto3.Session(profile_name='Ayushi15')
s3 = session.client('s3')

s3.delete_object(
    Bucket='ayushi-sdk-demo-12345',
    Key='hello.txt'
)
print("Deleted")