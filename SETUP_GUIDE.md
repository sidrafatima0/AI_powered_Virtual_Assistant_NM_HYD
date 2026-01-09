# NMIMS Campus Assistant - Setup Guide

## 🚨 Current Issues Preventing the Chatbot from Working

### **Issue #1: Missing .env File (CRITICAL)**
Your application needs AWS credentials and configuration.

#### **Solution:**
1. Copy `.env.example` to `.env`:
   ```powershell
   Copy-Item .env.example .env
   ```

2. Edit `.env` and fill in:
   - **AWS Credentials** (from AWS IAM Console)
   - **S3 Bucket Name** (create one if needed)
   - **Secret Key** (generate using the command in the file)
   - **Admin Password Hash** (generate using the command in the file)

---

### **Issue #2: No Services Running (CRITICAL)**
Your Docker isn't running, and no Python processes are active.

#### **Solution A: Using Docker (Recommended)**
```powershell
# Start Docker Desktop first, then:
cd "d:\Capstone Project\New folder\New folder"
docker-compose up --build
```

#### **Solution B: Run Manually (Alternative)**
```powershell
# Terminal 1 - Admin Service
cd "d:\Capstone Project\New folder\New folder\Admin"
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

```powershell
# Terminal 2 - User Service
cd "d:\Capstone Project\New folder\New folder\User"
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

---

### **Issue #3: No Documents Uploaded (EXPECTED)**
Your knowledge base is empty until you upload documents.

#### **Solution:**
1. Access Admin Panel: http://localhost:5000
2. Login with credentials from `.env`
3. Upload PDFs/Excel files for each school (SBM, SOL, SOC, STME, SPTM, general)
4. Wait for processing (~30 seconds per document)
5. Test chatbot at: http://localhost:8086

---

### **Issue #4: AWS Permissions (POTENTIAL)**
Your AWS IAM user needs specific permissions.

#### **Required IAM Permissions:**
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:PutObject",
        "s3:GetObject",
        "s3:DeleteObject",
        "s3:ListBucket"
      ],
      "Resource": [
        "arn:aws:s3:::your-bucket-name",
        "arn:aws:s3:::your-bucket-name/*"
      ]
    },
    {
      "Effect": "Allow",
      "Action": [
        "bedrock:InvokeModel"
      ],
      "Resource": "*"
    },
    {
      "Effect": "Allow",
      "Action": [
        "textract:StartDocumentTextDetection",
        "textract:GetDocumentTextDetection"
      ],
      "Resource": "*"
    }
  ]
}
```

---

## 📋 Quick Start Checklist

- [ ] Create `.env` file with all credentials
- [ ] Generate FLASK_SECRET_KEY: `python -c "import secrets; print(secrets.token_hex(32))"`
- [ ] Generate ADMIN_HASHED_PASSWORD: `python -c "from flask_bcrypt import Bcrypt; print(Bcrypt().generate_password_hash('yourpassword').decode('utf-8'))"`
- [ ] Create S3 bucket in AWS (region: ap-south-1)
- [ ] Verify AWS IAM permissions
- [ ] Enable Bedrock models in AWS Console (Mistral Mixtral 8x7b)
- [ ] Start services (Docker or manual)
- [ ] Login to Admin panel (http://localhost:5000)
- [ ] Upload at least one document
- [ ] Test chatbot (http://localhost:8086)

---

## 🔍 Debugging Commands

### Check if services are running:
```powershell
# Docker
docker ps

# Manual
Get-Process | Where-Object {$_.ProcessName -like "*python*"}
```

### View logs:
```powershell
# Docker
docker-compose logs -f admin
docker-compose logs -f user

# Manual - check terminal output
```

### Test AWS connection:
```python
import boto3
import os
from dotenv import load_dotenv

load_dotenv()

s3 = boto3.client('s3',
    aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
    aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
    region_name=os.getenv('AWS_DEFAULT_REGION')
)

print(s3.list_buckets())
```

---

## 🎯 Expected Workflow

1. **Admin uploads document** → Saved to S3
2. **Document processed** → Chunked + Embedded
3. **Added to FAISS index** → Uploaded to S3
4. **User app notified** → Reloads vector stores
5. **User asks question** → Query classified → Searches relevant index → LLM generates answer

---

## 📝 Common Errors & Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| "Missing AWS credentials" | No .env file | Create .env with credentials |
| "Connection refused" | Services not running | Start Docker or run manually |
| "No relevant documents found" | Empty knowledge base | Upload documents via Admin |
| "Unauthorized" | Wrong admin password | Regenerate hash in .env |
| "Textract failed" | Missing IAM permission | Add Textract permissions |
| "Bedrock access denied" | Model not enabled | Enable in AWS Bedrock Console |

---

## 🆘 Still Not Working?

1. Check terminal/Docker logs for specific errors
2. Verify `.env` file is in the root directory (same level as docker-compose.yml)
3. Ensure AWS region has Bedrock access (ap-south-1 should work)
4. Try uploading a simple .txt file first (easier to debug than PDF)
5. Check S3 bucket has folders: `nmims_rag/` and `source_documents/`
