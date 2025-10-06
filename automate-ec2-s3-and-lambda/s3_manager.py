import boto3
from botocore.exceptions import ClientError

class S3Manager:
    def __init__(self, region_name="us-east-1"):
        self.s3 = boto3.client("s3", region_name=region_name)

    def create_bucket(self, bucket_name):
        """
        Create a new bucket.
        """
        try:
            print(f"Creating a new Bucket name: {bucket_name}")
            self.s3.create_bucket(Bucket=bucket_name)
            print(f"Bucket Created Successfully.")
        except ClientError as e:
            print(f"Failed to create Bucket. Error: {e}")


    def list_buckets(self):
        """
        List all S3 Buckets
        """
        try:
            response = self.s3.list_buckets()
            buckets = [b["Name"] for b in response["Buckets"]]
            return buckets
        
        except ClientError as e:
            print(f"Failed to list the bucket. Error: {e}")
            return []
        

    def delete_bucket(self, bucket_name):
        """
        Delete a S3 bucket.
        """
        try:
            print(f"Deleting Bucket: {bucket_name}")
            self.s3.delete_bucket(Bucket = bucket_name)
            print(f"Successfully delted the bucket: {bucket_name}")
        
        except ClientError as e:
            print(f"Failed to delete the Bucket. Error: {e}")