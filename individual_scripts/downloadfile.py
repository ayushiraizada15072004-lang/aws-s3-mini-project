import boto3

session = boto3.Session(profile_name='Ayushi15')
s3 = session.client('s3')

s3.download_file(
    'ayushi-sdk-demo-12345',
    'hello.txt',
    'downloaded.txt'
)
print("Downloaded")