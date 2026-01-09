# Test AWS Connection Script
# Run this to verify your AWS credentials are working

import boto3
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

print("=" * 60)
print("AWS Connection Test")
print("=" * 60)
print()

# Get credentials
AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
AWS_REGION = os.getenv("AWS_DEFAULT_REGION", "ap-south-1")
BUCKET_NAME = os.getenv("BUCKET_NAME")

# Check if credentials exist
print("1. Checking .env configuration...")
if not AWS_ACCESS_KEY_ID:
    print("   ✗ AWS_ACCESS_KEY_ID is missing!")
else:
    print(f"   ✓ AWS_ACCESS_KEY_ID: {AWS_ACCESS_KEY_ID[:10]}...")

if not AWS_SECRET_ACCESS_KEY:
    print("   ✗ AWS_SECRET_ACCESS_KEY is missing!")
else:
    print(f"   ✓ AWS_SECRET_ACCESS_KEY: {AWS_SECRET_ACCESS_KEY[:10]}...")

if not BUCKET_NAME:
    print("   ✗ BUCKET_NAME is missing!")
else:
    print(f"   ✓ BUCKET_NAME: {BUCKET_NAME}")

print(f"   ✓ AWS_REGION: {AWS_REGION}")
print()

# Test S3 connection
print("2. Testing S3 connection...")
try:
    s3_client = boto3.client(
        's3',
        aws_access_key_id=AWS_ACCESS_KEY_ID,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
        region_name=AWS_REGION
    )
    
    # List buckets
    response = s3_client.list_buckets()
    print(f"   ✓ Successfully connected to S3")
    print(f"   ✓ Found {len(response['Buckets'])} buckets")
    
    # Check if our bucket exists
    bucket_exists = any(b['Name'] == BUCKET_NAME for b in response['Buckets'])
    if bucket_exists:
        print(f"   ✓ Bucket '{BUCKET_NAME}' exists")
    else:
        print(f"   ✗ Bucket '{BUCKET_NAME}' NOT FOUND!")
        print(f"   Available buckets: {[b['Name'] for b in response['Buckets']]}")
        
except Exception as e:
    print(f"   ✗ S3 connection failed: {e}")
    
print()

# Test Bedrock connection
print("3. Testing Bedrock connection...")
try:
    bedrock_client = boto3.client(
        'bedrock-runtime',
        aws_access_key_id=AWS_ACCESS_KEY_ID,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
        region_name=AWS_REGION
    )
    print(f"   ✓ Bedrock client initialized")
    print(f"   ⚠ Note: Full test requires invoking a model (costs money)")
    
except Exception as e:
    print(f"   ✗ Bedrock connection failed: {e}")
    
print()

# Test Textract connection
print("4. Testing Textract connection...")
try:
    textract_client = boto3.client(
        'textract',
        aws_access_key_id=AWS_ACCESS_KEY_ID,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
        region_name=AWS_REGION
    )
    print(f"   ✓ Textract client initialized")
    print(f"   ⚠ Note: Full test requires processing a document (costs money)")
    
except Exception as e:
    print(f"   ✗ Textract connection failed: {e}")

print()
print("=" * 60)
print("Connection test complete")
print("=" * 60)
