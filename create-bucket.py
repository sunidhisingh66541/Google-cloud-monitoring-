from google.cloud import storage
import uuid
 
PROJECT_ID = "monitoring-project-492511"
BUCKET_NAME = f"wif-bucket-{uuid.uuid4().hex[:8]}"
 
def create_bucket(project_id, bucket_name):
    client = storage.Client(project=project_id
    bucket = storage.Bucket(client, bucket_name)
    bucket.location = "US"
 
    bucket = client.create_bucket(bucket)
 
    print(f"✅ Bucket created: {bucket.name}")
 
if __name__ == "__main__":
    create_bucket(PROJECT_ID, BUCKET_NAME)
