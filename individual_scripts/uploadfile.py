import boto3
import os

session = boto3.Session(profile_name='Ayushi15')
s3 = session.client('s3')

file_path = os.path.join(os.path.dirname(__file__), 'hello.txt')

s3.upload_file(
    file_path,
    'ayushi-sdk-demo-12345',
    'hello.txt'
)
print("Uploaded")