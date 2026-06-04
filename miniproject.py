import boto3
import os

session = boto3.Session(profile_name='Ayushi15')
s3 = session.client('s3')

# 1. List all buckets
print("--- Listing Buckets ---")
response = s3.list_buckets()
for bucket in response['Buckets']:
    print(bucket['Name'])

# 2. Create a bucket
print("\n--- Creating Bucket ---")
s3.create_bucket(Bucket='ayushi-mini-project-12345')
print("Bucket Created")

# 3. Upload a file
print("\n--- Uploading File ---")
file_path = os.path.join(os.path.dirname(__file__), 'hello.txt')
s3.upload_file(file_path, 'ayushi-mini-project-12345', 'hello.txt')
print("Uploaded")

# 4. List objects
print("\n--- Listing Objects ---")
response = s3.list_objects_v2(Bucket='ayushi-mini-project-12345')
for obj in response.get('Contents', []):
    print(obj['Key'])

# 5. Download file
print("\n--- Downloading File ---")
s3.download_file('ayushi-mini-project-12345', 'hello.txt', 'downloaded2.txt')
print("Downloaded")

# 6. Delete file
print("\n--- Deleting File ---")
s3.delete_object(Bucket='ayushi-mini-project-12345', Key='hello.txt')
print("Deleted")