# 🎓 NMIMS Campus Assistant - RAG-Based Chatbot

An intelligent, multi-lingual chatbot system for SVKM's NMIMS Hyderabad Campus that answers student queries using Retrieval-Augmented Generation (RAG) with AWS Bedrock and FAISS vector search.

## 🚀 **Why You're Not Getting Answers**

### **The Problem**
Your chatbot needs 3 things to work:
1. ✅ **Code** (You have this - it's well-written!)
2. ❌ **AWS Configuration** (.env file is missing)
3. ❌ **Documents** (Knowledge base is empty)

### **The Solution**
Follow the steps in `SETUP_GUIDE.md` - it takes ~10 minutes.

---

## 📋 **Quick Start (5 Steps)**

### **Step 1: Clone/Navigate to Project**
```powershell
cd "d:\Capstone Project\New folder\New folder"
```

### **Step 2: Create .env File**
```powershell
# Copy the example
Copy-Item .env.example .env

# Generate credentials
pip install flask-bcrypt
python generate_credentials.py

# Edit .env with:
# - AWS credentials from AWS Console
# - Generated secret key and password hash
# - Your S3 bucket name
```

### **Step 3: Test AWS Connection**
```powershell
python test_aws_connection.py
```

### **Step 4: Start Services**
```powershell
# Option A: Docker (Recommended)
docker-compose up --build

# Option B: PowerShell script
.\start.ps1

# Option C: Manual
# Terminal 1: cd Admin && python app.py
# Terminal 2: cd User && python app.py
```

### **Step 5: Upload Documents**
1. Open http://localhost:5000
2. Login with credentials from `.env`
3. Upload PDFs/Excel files
4. Test at http://localhost:8086

---

## 🏗️ **Architecture**

```
┌─────────────────┐      ┌──────────────┐      ┌─────────────┐
│  Admin Portal   │──────▶│  AWS S3      │◀─────│  User Chat  │
│  (Port 5000)    │      │  (Docs +     │      │ (Port 8086) │
│                 │      │   Indices)   │      │             │
│ • Upload docs   │      └──────────────┘      │ • Ask Q's   │
│ • Manage KB     │             │              │ • Get A's   │
│ • Rebuild index │             ▼              │ • Voice in  │
└─────────────────┘      ┌──────────────┐      └─────────────┘
                         │ AWS Bedrock  │
                         │ • LLM        │
                         │ • Embeddings │
                         └──────────────┘
```

### **Data Flow**
1. **Upload** → Document saved to S3
2. **Process** → Chunked (1000 chars, 200 overlap)
3. **Embed** → AWS Titan v2 embeddings
4. **Index** → FAISS vector store (per school)
5. **Query** → LLM classifies school context
6. **Search** → Federated search across indices
7. **Generate** → Mistral Mixtral 8x7b creates answer
8. **Cite** → Sources with page numbers returned

---

## 🎯 **Features**

### **Admin Panel**
- ✅ Secure login with bcrypt
- ✅ Multi-school support (SBM, SOL, SOC, STME, SPTM, general)
- ✅ Document classification (placement, calendar, SRB, book_list, other)
- ✅ Smart incremental upload (no full rebuild needed)
- ✅ Manual rebuild option
- ✅ Real-time sync with User app

### **User Chatbot**
- ✅ Context-aware responses
- ✅ Automatic school classification
- ✅ Ambiguity handling ("Which school?")
- ✅ Chat history support
- ✅ Source citations
- ✅ Multi-language (50+ languages via Google Translate)
- ✅ Voice input (Whisper transcription)

---

## 📁 **Project Structure**

```
.
├── .env                    # Configuration (CREATE THIS!)
├── .env.example            # Template
├── docker-compose.yml      # Container orchestration
├── start.ps1               # Windows startup script
├── generate_credentials.py # Helper to create .env values
├── test_aws_connection.py  # AWS connectivity test
├── SETUP_GUIDE.md          # Detailed troubleshooting
│
├── Admin/                  # Admin Service (Port 5000)
│   ├── app.py              # Flask app with auth
│   ├── backend_processor.py# Document processing & vector stores
│   ├── Dockerfile
│   ├── requirements.txt
│   └── templates/
│       ├── index.html      # Dashboard
│       └── login.html
│
└── User/                   # User Service (Port 8086)
    ├── app.py              # Flask chatbot API
    ├── rag_backend.py      # RAG query processing
    ├── Dockerfile
    ├── requirements.txt
    └── templates/
        └── index.html      # Chat widget
```

---

## 🔧 **Technology Stack**

| Layer | Technology |
|-------|-----------|
| **Backend** | Flask, Python 3.10 |
| **LLM** | AWS Bedrock (Mistral Mixtral 8x7b) |
| **Embeddings** | AWS Bedrock (Titan Text v2) |
| **Vector DB** | FAISS |
| **OCR** | AWS Textract + PyPDF fallback |
| **Storage** | AWS S3 |
| **Translation** | Google Translate API |
| **Voice** | OpenAI Whisper (base model) |
| **Auth** | Flask-Login + Bcrypt |
| **Orchestration** | LangChain |
| **Deployment** | Docker + Gunicorn |

---

## 🔐 **Required AWS Permissions**

Your IAM user needs:
```json
{
  "Effect": "Allow",
  "Action": [
    "s3:PutObject", "s3:GetObject", "s3:DeleteObject", "s3:ListBucket",
    "bedrock:InvokeModel",
    "textract:StartDocumentTextDetection", "textract:GetDocumentTextDetection"
  ],
  "Resource": "*"
}
```

---

## 🧪 **Testing**

### **Manual Test**
1. Upload a simple `.txt` file via Admin
2. Wait 30 seconds for processing
3. Ask question at User portal
4. Verify response + source citation

### **Automated Test**
```powershell
# Test AWS
python test_aws_connection.py

# Test embedding (costs ~$0.01)
python -c "from Admin.backend_processor import bedrock_embeddings; print(bedrock_embeddings.embed_query('test')[:5])"
```

---

## 🐛 **Troubleshooting**

| Symptom | Diagnosis | Fix |
|---------|-----------|-----|
| "No answers" | Empty knowledge base | Upload documents via Admin |
| "Connection refused" | Services not running | Run `.\start.ps1` |
| "AWS credentials" | Missing/wrong .env | Check credentials in AWS Console |
| "Textract failed" | IAM permissions | Add Textract permissions |
| "Bedrock denied" | Model not enabled | Enable in AWS Bedrock Console |
| "Import errors" | Missing dependencies | `pip install -r requirements.txt` |

**Still stuck?** Check `SETUP_GUIDE.md` for detailed solutions.

---

## 📊 **Cost Estimate**

| Service | Usage | Monthly Cost |
|---------|-------|--------------|
| **Bedrock LLM** | 1M tokens/month | ~$4.00 |
| **Bedrock Embeddings** | 10K docs | ~$0.50 |
| **S3 Storage** | 10 GB | ~$0.23 |
| **Textract** | 1K pages | ~$1.50 |
| **Total** | Light usage | **~$6-8/month** |

---

## 🤝 **Contributing**

This is a capstone project. For issues:
1. Check `SETUP_GUIDE.md`
2. Verify `.env` configuration
3. Run `test_aws_connection.py`
4. Check Docker/terminal logs

---

## 📄 **License**

Educational project for SVKM's NMIMS Hyderabad Campus.

---

## 👨‍💻 **Author**

Capstone Project - NMIMS Hyderabad

---

## 🎯 **Next Steps**

1. **Right now**: Run `python generate_credentials.py`
2. **Then**: Fill in `.env` with AWS credentials
3. **Finally**: Run `.\start.ps1` and upload a document

**Your chatbot will work once you complete these 3 steps!**
# AI_powered_Virtual_Assistant_NM_HYD
