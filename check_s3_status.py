import boto3
import os
from dotenv import load_dotenv

load_dotenv()

s3 = boto3.client('s3',
    aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
    aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
    region_name=os.getenv('AWS_DEFAULT_REGION')
)

bucket = os.getenv('BUCKET_NAME')

# Check source documents
print("Checking S3 bucket contents...")
print()
try:
    response = s3.list_objects_v2(Bucket=bucket, Prefix='source_documents/')
    count = response.get('KeyCount', 0)
    print(f"📄 Source Documents: {count}")
    if count > 0:
        for obj in response.get('Contents', [])[:10]:
            if not obj['Key'].endswith('/'):
                print(f"  - {obj['Key']}")
    else:
        print("  ⚠ No documents uploaded yet")
except Exception as e:
    print(f"  ✗ Error: {e}")

print()

# Check vector stores
print("📊 Vector Stores:")
schools = ["SBM", "SOL", "SOC", "STME", "SPTM", "general"]
for school in schools:
    try:
        s3.head_object(Bucket=bucket, Key=f"nmims_rag/{school}/vector_store.faiss")
        print(f"  ✓ {school} - index exists")
    except:
        print(f"  ✗ {school} - index missing")
