# NMIMS Hyderabad Campus RAG Chatbot - Complete Documentation

## 📋 Table of Contents
1. [Project Overview](#project-overview)
2. [Architecture](#architecture)
3. [Features](#features)
4. [Technical Stack](#technical-stack)
5. [System Components](#system-components)
6. [Key Features Deep Dive](#key-features-deep-dive)
7. [Installation & Setup](#installation--setup)
8. [API Documentation](#api-documentation)
9. [Usage Guide](#usage-guide)
10. [AI/ML Components](#aiml-components)
11. [Security & Best Practices](#security--best-practices)
12. [Future Enhancements](#future-enhancements)

---

## 📖 Project Overview

### Purpose
An intelligent, conversational AI assistant designed specifically for SVKM's NMIMS Hyderabad Campus to provide accurate, context-aware information about academic policies, programs, facilities, and campus life.

### Key Objectives
- **24/7 Availability**: Instant answers to student queries anytime
- **Accuracy**: Retrieval-Augmented Generation (RAG) ensures responses based on official documents
- **Multi-School Support**: Handles queries across 5 schools (SBM, SOL, SOC, STME, SPTM)
- **Multilingual**: Supports English, Hindi, and Telugu
- **Conversational**: Natural, friendly interactions with personalization

### Target Users
- Prospective students researching programs
- Current students seeking policies/procedures
- Parents inquiring about campus facilities
- Faculty/Staff needing quick policy references

---

## 🏗️ Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER INTERFACE                            │
│  (HTML/CSS/JavaScript - Chat Widget with Voice Input)           │
└──────────────────────────┬──────────────────────────────────────┘
                           │ HTTPS/REST API
┌──────────────────────────┴──────────────────────────────────────┐
│                    USER SERVICE (Flask - Port 8086)              │
│  • Chat API (/api/chat)                                          │
│  • Transcription (/api/transcribe - Whisper)                    │
│  • Feedback Collection (/api/feedback)                           │
│  • Source Retrieval (/api/sources)                               │
│  • Knowledge Base Refresh (/api/refresh-knowledge-base)          │
└──────────────────────────┬──────────────────────────────────────┘
                           │
┌──────────────────────────┴──────────────────────────────────────┐
│                    RAG BACKEND ENGINE                            │
│  • Query Classification (Heuristics + LLM)                       │
│  • School Detection (Regex + NLP)                                │
│  • Conversational Intelligence (Greetings/Thanks/Farewells)      │
│  • Federated Search (Multi-Vector Store)                         │
│  • Context Building & Prompt Engineering                         │
│  • Response Generation (Bedrock LLM)                             │
└──────────────────────────┬──────────────────────────────────────┘
                           │
┌──────────────────────────┴──────────────────────────────────────┐
│                    VECTOR STORES (FAISS)                         │
│  • SBM Index (School of Business Management)                     │
│  • SOL Index (School of Law)                                     │
│  • SOC Index (School of Commerce)                                │
│  • STME Index (School of Technology Management & Engineering)    │
│  • SPTM Index (School of Pharmacy & Technology Management)       │
│  • General Index (Campus-wide policies)                          │
└──────────────────────────┬──────────────────────────────────────┘
                           │
┌──────────────────────────┴──────────────────────────────────────┐
│                    ADMIN SERVICE (Flask - Port 5000)             │
│  • Document Upload (PDF/Excel)                                   │
│  • Knowledge Base Management                                     │
│  • Document Processing (AWS Textract)                            │
│  • Chunking & Embedding (Bedrock Titan)                          │
│  • Index Building & S3 Upload                                    │
└──────────────────────────┬──────────────────────────────────────┘
                           │
┌──────────────────────────┴──────────────────────────────────────┐
│                    AWS CLOUD SERVICES                            │
│  • S3: Document & Vector Store Storage                           │
│  • Bedrock Runtime: LLM (Mistral Mixtral 8x7b)                   │
│  • Bedrock Embeddings: Titan Text Embeddings v2                  │
│  • Textract: PDF OCR & Table Extraction                          │
└──────────────────────────────────────────────────────────────────┘
```

### Data Flow

```
User Query → Translation (if needed) → Conversational Check → 
School Detection → Query Classification → Federated Search → 
Context Assembly → LLM Generation → Translation (if needed) → 
Response Display + Sources
```

---

## ✨ Features

### 🤖 Core AI Features

1. **Intelligent Query Classification**
   - Deterministic regex-based school detection
   - LLM fallback classifier for ambiguous queries
   - Course-specific keyword mapping (B.Tech → STME, MBA → SBM)
   - Context-aware follow-up handling

2. **Federated Search Strategy**
   - **Specific School Query**: Search school + general indexes
   - **UG Program Query**: Search all UG schools (SOL, SOC, STME, SPTM) + general
   - **PG Program Query**: Search PG schools (SBM) + general
   - **General Campus Query**: Search all schools + general
   - Optimized k-values: k=1 for multi-school, k=2 for specific

3. **Conversational Intelligence**
   - Welcome greetings with name collection
   - Opt-out support for privacy
   - Appreciation acknowledgment (thank you responses)
   - Personalized farewells
   - Name usage throughout conversation
   - Natural, context-aware dialogue

4. **Smart Disambiguation**
   - Detects ambiguous keywords (calendar, exams, attendance)
   - Forces clarification when school context missing
   - Remembers school context across conversation turns
   - Uses chat history for context resolution

5. **Scope Enforcement**
   - Rejects queries about other institutions (BITS, IIT, NIT, etc.)
   - Maintains strict NMIMS-only knowledge boundary
   - Prevents hallucination on out-of-scope topics

### 🌍 Multilingual Support

- **Supported Languages**: English, Hindi (हिंदी), Telugu (తెలుగు)
- **Translation Pipeline**: 
  - Query: Source Language → English
  - Processing: All RAG operations in English
  - Response: English → Target Language
- **Deep Translator Integration**: Google Translate API for high accuracy

### 🎤 Voice Input

- **Whisper ASR Integration**: OpenAI Whisper base model
- **Audio Format**: WebM with Opus codec
- **Windows Compatibility**: Fixed temp file handling (mkstemp pattern)
- **Real-time Transcription**: < 2 seconds for typical queries
- **Visual Feedback**: Animated microphone button during recording

### 📊 Feedback System

- **User Ratings**: Up/down or 1-5 scale
- **Comment Collection**: Optional detailed feedback
- **Persistence**: JSONL format for easy analysis
- **Metadata Tracking**: Query, answer, sources, timestamp, request ID

### 📄 Source Citations

- **Document References**: File name + page number
- **Snippet Preview**: 500-character excerpts
- **Clickable Sources**: Expandable source cards in UI
- **Metadata Preservation**: School context, document type

### 🎨 User Experience

- **Responsive Design**: Mobile-first, desktop-optimized
- **Accessibility**: ARIA labels, keyboard navigation
- **Professional Branding**: NMIMS colors (red #D2232A, gray #4a4a4a)
- **Loading States**: Typing indicators, skeleton screens
- **Error Handling**: Offline detection, retry logic, timeout management

---

## 🛠️ Technical Stack

### Backend
- **Framework**: Flask 2.3+
- **Python**: 3.9+
- **Vector Database**: FAISS (Facebook AI Similarity Search)
- **LLM Orchestration**: LangChain
- **Environment Management**: python-dotenv

### Frontend
- **UI Framework**: Tailwind CSS 3.x
- **JavaScript**: Vanilla ES6+ (no framework dependencies)
- **Icons**: SVG inline
- **Fonts**: Google Fonts (Open Sans)

### AI/ML Models
- **LLM**: AWS Bedrock - Mistral Mixtral 8x7b Instruct
- **Embeddings**: AWS Bedrock - Amazon Titan Text Embeddings v2
- **ASR**: OpenAI Whisper (base model)
- **Translation**: Google Translate via deep_translator

### Cloud Infrastructure
- **Storage**: AWS S3
- **Compute**: AWS Bedrock Runtime
- **OCR**: AWS Textract
- **Region**: ap-south-1 (Mumbai)

### Development Tools
- **Version Control**: Git
- **Package Manager**: pip
- **Configuration**: .env files
- **Logging**: Python logging module

---

## 🔧 System Components

### 1. Admin Service (`Admin/`)

**Purpose**: Document management and knowledge base creation

**Key Files**:
- `app.py`: Flask app for admin interface
- `backend_processor.py`: Document processing pipeline
- `templates/index.html`: Admin dashboard UI

**Responsibilities**:
- Document upload (drag-and-drop)
- PDF/Excel parsing (Textract for PDFs, pandas for Excel)
- Text chunking (500-char chunks, 50-char overlap)
- Embedding generation (Bedrock Titan)
- FAISS index creation
- S3 upload of indexes
- Trigger user service refresh

**Endpoints**:
- `GET /`: Admin dashboard
- `POST /upload`: Upload documents to school context
- `POST /rebuild`: Rebuild all knowledge bases

### 2. User Service (`User/`)

**Purpose**: Chat interface and RAG query processing

**Key Files**:
- `user.py`: Flask app for user API
- `rag_backend.py`: Core RAG engine
- `templates/index.html`: Chat widget UI

**Responsibilities**:
- Chat API handling
- Query translation (multilingual)
- RAG pipeline execution
- Response translation
- Voice transcription (Whisper)
- Feedback collection
- Source snippet retrieval

**Endpoints**:
- `GET /`: Chat interface
- `POST /api/chat`: Process user queries
- `POST /api/transcribe`: Audio → Text
- `POST /api/feedback`: Collect user feedback
- `GET /api/sources`: Get document snippets
- `POST /api/refresh-knowledge-base`: Reload indexes (authenticated)

### 3. RAG Backend Engine (`User/rag_backend.py`)

**Core Class**: `RAGBackend`

**Pattern Matching Systems**:

```python
# School Detection Patterns
_school_patterns = {
    "SBM": [MBA, business management, ...]
    "SOL": [law, BA LLB, BBA LLB, ...]
    "SOC": [commerce, BBA, BBA Honours, ...]
    "STME": [engineering, B.Tech, CSE, data science, ...]
    "SPTM": [pharmacy, B.Pharm, pharma tech, ...]
}

# Ambiguous Keywords (require school context)
_ambiguous_keywords = [
    academic calendar, exam dates, attendance,
    placements, book list, srb, class timings, ...
]

# General Keywords (campus-wide)
_general_keywords = [
    holiday list, campus address, vice chancellor,
    ragging policy, hostel, library, ...
]

# Conversational Patterns
_greeting_patterns = [hi, hello, good morning, ...]
_appreciation_patterns = [thank you, thanks, helpful, ...]
_farewell_patterns = [bye, goodbye, see you, ...]
```

**Key Methods**:

1. `get_rag_response(query, chat_history, user_name)`:
   - Main pipeline orchestrator
   - Handles conversational flows
   - Performs federated search
   - Generates final response

2. `_classify_query(query)`:
   - LLM-based query classification
   - Returns school context or "AMBIGUOUS"

3. `_extract_school_from_text(text)`:
   - Regex-based school detection
   - Fast, deterministic
   - Prevents "liberal arts" false positives

4. `_load_all_vector_stores()`:
   - Downloads indexes from S3
   - Loads 6 FAISS indexes (5 schools + general)
   - Handles missing indexes gracefully

5. `get_source_snippet(source_file, page_num)`:
   - Retrieves specific document excerpts
   - 500-char limit for readability

---

## 🎯 Key Features Deep Dive

### Feature 1: Course-Specific School Detection

**Problem**: Users ask "What's the admission process for B.Tech?" without mentioning STME.

**Solution**: Comprehensive course keyword mapping

**Implementation**:
```python
# Regex patterns for each school's courses
"STME": [
    r"\bB\.?Tech\b",
    r"\bCSE\b",
    r"\bCS\s+&\s+DS\b",
    r"\bdata\s+science\b",
    r"\bcomputer\s+engineering\b"
]

"SPTM": [
    r"\bB\.?Pharm\b",
    r"\bpharma\s+tech\b",
    r"\bB\.?Pharm\s*\+\s*MBA\b",
    r"\bintegrated\s+b\.?pharm\b"
]
```
**Result**: 
- ✅ "B.Tech admission process" → Auto-routes to STME
- ✅ "BBA LLB eligibility" → Auto-routes to SOL
- ✅ "MBA fees structure" → Auto-routes to SBM

### Feature 2: Intelligent Conversation Flow

**Welcome Sequence**:
```
User: Hi
Bot: Hello! Welcome to SVKM's NMIMS Hyderabad Campus Assistant...
     May I know your name? (You can share your name or type 'skip')

User: I'm Rahul
Bot: Nice to meet you, Rahul! I'm here to help you with any questions...

User: What's the holiday list?
Bot: [RAG response with sources]

User: Thanks!
Bot: You're very welcome, Rahul! I'm glad I could help...
```

**Key Logic**:
- First greeting → Ask name
- Name provided → Store in state, use throughout
- Skip/decline → Continue without name
- Subsequent greetings → Personalized welcome
- Appreciation → Contextual acknowledgment
- Farewell → Warm goodbye with best wishes

### Feature 3: Federated Search Architecture

**Strategy**: Search multiple indexes based on query type

**Query Types & Search Patterns**:

| Query Type | Example | Indexes Searched | k-value |
|------------|---------|------------------|---------|
| Specific School | "SBM exam dates" | SBM + general | k=2 |
| UG Program | "UG grading policy" | SOL, SOC, STME, SPTM + general | k=1 |
| PG Program | "PG attendance rules" | SBM + general | k=1 |
| General Campus | "Holiday list" | ALL schools + general | k=1 |

**Benefits**:
- Comprehensive coverage for general queries
- Focused results for specific schools
- Reduced UI clutter (k=1 for multi-school)
- Faster retrieval (fewer documents)

### Feature 4: Disambiguation with Memory

**Scenario**: User asks "What's the academic calendar?" without school

**Flow**:
```
User: What's the academic calendar?
Bot: That's a good question. Which school are you asking about? 
     (e.g., SBM, SOL, SOC, STME, or SPTM)

User: SOL
Bot: [Retrieves from SOL + general, remembers SOL for next query]

User: What about exam dates?
Bot: [Uses SOL from history automatically]
```

**Implementation**:
- Detects ambiguous keywords
- Returns clarification prompt
- Next query checks if previous was ambiguous
- Extracts school from follow-up
- Reuses original question with school context

### Feature 5: Scope Boundary Enforcement

**Problem**: Users might ask about other universities (BITS Pilani, IIT, etc.)

**Solution**: Institution detection and rejection

**Implementation**:
```python
_other_institution_keywords = [
    r"\bBITS\s+Pilani\b",
    r"\bIIT\b",
    r"\bNIT\b",
    r"\bIIM\b",
    # ... 20+ patterns
]

# Early check in pipeline
if self._mentions_other_institution(query):
    return {
        "answer": "I'm sorry, I can only answer questions about 
                   SVKM's NMIMS Hyderabad Campus...",
        "sources": []
    }
```

**Benefits**:
- Prevents hallucination
- Sets clear expectations
- Maintains trust (only authoritative info)

---

## 📥 Installation & Setup

### Prerequisites
- Python 3.9+
- AWS Account with Bedrock access
- S3 Bucket
- FFmpeg (for Whisper audio processing)

### Step 1: Clone & Environment Setup

```bash
# Clone repository
cd "d:\Capstone Project\New folder\New folder"

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

### Step 2: AWS Configuration

Create `.env` file:
```env
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key
AWS_DEFAULT_REGION=ap-south-1
BUCKET_NAME=your-bucket-name

BEDROCK_EMBEDDING_MODEL_ID=amazon.titan-embed-text-v2:0
BEDROCK_LLM_MODEL_ID=mistral.mixtral-8x7b-instruct-v0:1

FLASK_SECRET_KEY=your_random_secret_key_here
FEEDBACK_FILE=./feedback.jsonl
```

### Step 3: S3 Bucket Structure

Create folders in S3:
```
your-bucket-name/
├── nmims_rag/
│   ├── SBM/
│   ├── SOL/
│   ├── SOC/
│   ├── STME/
│   ├── SPTM/
│   └── general/
└── documents/
    ├── SBM/
    ├── SOL/
    ├── SOC/
    ├── STME/
    ├── SPTM/
    └── general/
```

### Step 4: Start Services

**Admin Service** (Port 5000):
```bash
cd Admin
python app.py
```

**User Service** (Port 8086):
```bash
cd User
python user.py
```

### Step 5: Upload Documents

1. Navigate to `http://localhost:5000`
2. Select school context (SBM, SOL, SOC, STME, SPTM, general)
3. Drag & drop PDFs/Excel files
4. Wait for processing
5. User service auto-refreshes

### Step 6: Access Chat

Navigate to `http://localhost:8086` to use the chat interface.

---

## 📡 API Documentation

### POST `/api/chat`

Process user queries with RAG pipeline.

**Request**:
```json
{
  "query": "What is the holiday list?",
  "language": "en",
  "history": [
    {"query": "Hi", "answer": "Hello! Welcome..."},
    {"query": "My name is Rahul", "answer": "Nice to meet you, Rahul!"}
  ],
  "user_name": "Rahul"
}
```

**Response**:
```json
{
  "answer": "Here is the holiday list for NMIMS Hyderabad...",
  "sources": [
    {"file": "Holiday_List_2024.pdf", "page": "1"},
    {"file": "General_SRB.pdf", "page": "5"}
  ],
  "request_id": "req_abc123",
  "confidence": 1.0,
  "conversation_type": "general_query",
  "user_name": "Rahul"
}
```

**Conversation Types**:
- `greeting`: Welcome message
- `name_captured`: User provided name
- `name_declined`: User skipped name
- `appreciation`: Thank you response
- `farewell`: Goodbye message
- `general_query`: Regular RAG query

### POST `/api/transcribe`

Convert audio to text using Whisper.

**Request**:
```json
{
  "audio_data": "data:audio/webm;base64,GkXfo59ChoEBQveB..."
}
```

**Response**:
```json
{
  "transcript": "What is the admission process for B.Tech?"
}
```

### POST `/api/feedback`

Collect user feedback.

**Request**:
```json
{
  "query": "What is the holiday list?",
  "answer": "Here is the holiday list...",
  "rating": "up",
  "comment": "Very helpful!",
  "sources": [{"file": "Holiday_List.pdf", "page": "1"}]
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Feedback recorded"
}
```

### GET `/api/sources`

Retrieve document snippet.

**Request**:
```
GET /api/sources?file_id=Holiday_List_2024.pdf&page=1
```

**Response**:
```json
{
  "snippet": "NMIMS Hyderabad Campus - Holiday List 2024\n\n1. Republic Day - January 26, 2024\n2. Holi - March 25, 2024..."
}
```

### POST `/api/refresh-knowledge-base`

Reload vector stores (authenticated).

**Headers**:
```
Authorization: your_flask_secret_key
```

**Response**:
```json
{
  "status": "success",
  "message": "Knowledge base reloaded."
}
```

---

## 📖 Usage Guide

### For Students

**Getting Information**:
1. Click chat button (bottom-right)
2. Greet the bot (optional but friendly!)
3. Share your name if you'd like personalization
4. Ask questions naturally:
   - "What's the B.Tech admission process?"
   - "Tell me about SOL exam dates"
   - "How do I apply for hostel?"
5. View sources for verification
6. Use voice input for hands-free queries
7. Switch language if preferred

**Best Practices**:
- Be specific: "SBM placement statistics" better than "placements"
- Mention school if known: "STME attendance policy"
- Use proper course names: "B.Tech in CSE" instead of "engineering"
- Follow up naturally: Bot remembers context

### For Administrators

**Managing Knowledge Base**:
1. Access admin panel: `http://localhost:5000`
2. Select school context carefully:
   - SBM: MBA programs, business policies
   - SOL: Law programs, legal procedures
   - SOC: Commerce programs, BBA policies
   - STME: Engineering programs, tech policies
   - SPTM: Pharmacy programs, pharma policies
   - general: Campus-wide (holidays, facilities, ragging policy)
3. Upload official documents only (PDFs preferred)
4. Verify processing success
5. Test queries in user interface

**Document Guidelines**:
- Clear, well-formatted PDFs
- Official letterhead preferred
- Avoid scanned images (use Textract-compatible formats)
- Keep file sizes reasonable (< 50MB)
- Use descriptive filenames

### For Developers

**Extending Functionality**:
1. Add new patterns to `_school_patterns` in `rag_backend.py`
2. Update classifier prompt for new rules
3. Test with representative queries
4. Monitor logs for classification accuracy
5. Adjust k-values if needed
6. Update documentation

**Debugging Tips**:
- Check logs: Both services log extensively
- Use `logger.info()` for flow tracking
- Test classification: Call `_extract_school_from_text()` directly
- Verify indexes: Check S3 for `.faiss` and `.pkl` files
- Test translations: Use English first, then other languages

---

## 🤖 AI/ML Components

### 1. Large Language Model (LLM)

**Model**: Mistral Mixtral 8x7b Instruct v0.1
- **Provider**: AWS Bedrock
- **Parameters**: 47B (8 experts, 7B each)
- **Context Window**: 32k tokens
- **Temperature**: 0.1 (deterministic)
- **Top-p**: 0.9 (nucleus sampling)
- **Max Tokens**: 1024

**Usage**:
- Query classification
- Response generation
- Context-based answering

**Prompt Engineering**:
```python
# Classification Prompt
"""
You are a strict classifier...
Rules:
1. Map explicit school references...
2. Course-specific mappings...
3. General campus-wide queries...
OUTPUT: Return ONLY one token...
"""

# RAG Prompt
"""
You are an official assistant for SVKM's NMIMS, Hyderabad Campus.
Use the "Context" to answer the "Question".
- Format your answer with bullets, numbers, bold
- Cite your sources
- If not in context, say "I don't have that information"
"""
```

### 2. Embedding Model

**Model**: Amazon Titan Text Embeddings v2
- **Provider**: AWS Bedrock
- **Dimensions**: 1024
- **Input**: Up to 8k tokens
- **Output**: Dense vector representation

**Usage**:
- Document chunking → Embeddings
- Query → Embedding
- Similarity search in FAISS

**Process**:
```python
# Document → Chunks → Embeddings → FAISS Index
chunk_size = 500
chunk_overlap = 50
embedding_dim = 1024
```

### 3. Vector Database

**Technology**: FAISS (Facebook AI Similarity Search)
- **Index Type**: Flat L2 (exact search)
- **Metric**: Euclidean distance
- **Storage**: Local + S3
- **Indexes**: 6 total (5 schools + 1 general)

**Search Strategy**:
```python
# Similarity search with k-value optimization
k = 1 if multi_school_query else 2
results = vector_store.similarity_search(query, k=k)
```

### 4. Speech Recognition

**Model**: OpenAI Whisper (base)
- **Size**: 74M parameters
- **Languages**: 99 supported
- **Accuracy**: ~95% WER for English
- **Speed**: ~2 seconds for 10s audio

**Processing Pipeline**:
```
Audio Input → WebM Codec → Temp File → Whisper → Transcript
```

### 5. Translation

**Service**: Google Translate via deep_translator
- **Languages**: English ↔ Hindi, Telugu
- **Method**: Neural Machine Translation
- **Fallback**: English if translation fails

**Bidirectional Flow**:
```
User Query (Hindi) → English → RAG Processing → 
English Response → Hindi → User
```

---

## 🔒 Security & Best Practices

### Security Measures

1. **API Authentication**:
   - Refresh endpoint requires secret key
   - CORS configured for specific origins
   - No sensitive data in URLs

2. **AWS Credentials**:
   - Environment variables only
   - Never committed to Git
   - Rotate regularly

3. **Input Validation**:
   - Query length limits
   - File type restrictions (PDF, Excel only)
   - Base64 validation for audio

4. **Error Handling**:
   - No stack traces to users
   - Generic error messages
   - Detailed logging server-side

5. **Data Privacy**:
   - No PII stored in logs
   - User names optional
   - Feedback anonymized

### Best Practices

1. **Code Organization**:
   - Separation of concerns (Admin/User services)
   - Modular RAG backend
   - Clear naming conventions

2. **Performance**:
   - Vector store caching
   - Deterministic heuristics before LLM
   - Optimized k-values
   - Snippet truncation (500 chars)

3. **Reliability**:
   - Graceful degradation (missing indexes)
   - Retry logic for API calls
   - Timeout handling (30s)
   - Offline detection

4. **Maintainability**:
   - Comprehensive logging
   - Type hints where applicable
   - Docstrings for key methods
   - Configuration via environment

5. **Testing**:
   - Test with representative queries
   - Verify classifications
   - Check all conversation flows
   - Multilingual testing

---

## 🚀 Future Enhancements

### Short-Term (3-6 months)

1. **Enhanced Analytics**:
   - Query frequency analysis
   - User satisfaction metrics
   - Common query patterns
   - Response time tracking

2. **Improved UI/UX**:
   - Dark mode support
   - Customizable chat themes
   - Export chat history
   - Bookmark important answers

3. **Advanced Features**:
   - Follow-up question suggestions
   - Related queries display
   - Document upload by users (for context)
   - Session persistence across devices

### Medium-Term (6-12 months)

1. **AI Improvements**:
   - Fine-tuned embeddings on NMIMS corpus
   - Custom LLM fine-tuning
   - Better intent recognition
   - Sentiment analysis for feedback

2. **Integration**:
   - Email notifications (application status)
   - Calendar integration (exam dates)
   - Payment gateway (fee payment)
   - Learning Management System (LMS)

3. **Content Expansion**:
   - Video content indexing
   - Image-based queries (campus map)
   - Alumni network integration
   - Career counseling module

### Long-Term (1-2 years)

1. **Personalization**:
   - User profiles (program, year)
   - Adaptive learning (user preferences)
   - Recommendation engine
   - Proactive notifications

2. **Advanced AI**:
   - Multi-modal RAG (text + images + video)
   - Real-time document updates
   - Conversational memory (long-term)
   - Emotion-aware responses

3. **Scale & Performance**:
   - Distributed vector stores
   - CDN for static assets
   - Load balancing
   - Kubernetes deployment

4. **Ecosystem**:
   - Mobile apps (iOS, Android)
   - Voice assistants (Alexa, Google)
   - WhatsApp bot integration
   - API for third-party developers

---

## 📊 Project Statistics

### Codebase Metrics
- **Total Lines**: ~3,500 LOC
- **Python Files**: 6 core files
- **HTML/JS**: 1,170 lines (chat widget)
- **Services**: 2 (Admin, User)
- **API Endpoints**: 8 total

### AI Model Metrics
- **Vector Stores**: 6 indexes
- **Embedding Dimensions**: 1024
- **LLM Parameters**: 47B
- **Supported Languages**: 3 (English, Hindi, Telugu)
- **School Patterns**: 50+ regex patterns
- **Conversational Patterns**: 15+ patterns

### Feature Coverage
- ✅ Multi-school support (5 schools)
- ✅ Multilingual (3 languages)
- ✅ Voice input (Whisper ASR)
- ✅ Conversational AI (greetings, thanks, farewells)
- ✅ Personalization (name tracking)
- ✅ Source citations
- ✅ Feedback collection
- ✅ Scope enforcement (NMIMS-only)
- ✅ Smart disambiguation
- ✅ Course-specific routing

---

## 🤝 Contributing

### Development Workflow
1. Create feature branch
2. Implement changes
3. Test thoroughly (all conversation flows)
4. Update documentation
5. Submit pull request

### Testing Checklist
- [ ] All school patterns working
- [ ] Conversational flows complete
- [ ] Multilingual support verified
- [ ] Voice input functional
- [ ] Source citations accurate
- [ ] Feedback collection working
- [ ] Error handling graceful
- [ ] Performance acceptable (< 3s response)

---

## 📞 Support & Contact

### For Issues
- Check logs first (Admin and User services)
- Verify AWS credentials and S3 access
- Test with simple queries first
- Review classifier logs for patterns

### Documentation
- This file: Complete reference
- `.env.example`: Configuration template
- `SETUP_GUIDE.md`: Step-by-step setup
- `README.md`: Quick start guide

---

## 📄 License

Proprietary - SVKM's NMIMS Hyderabad Campus
All Rights Reserved © 2025

---

## 🎓 Acknowledgments

- **NMIMS Hyderabad Campus**: For the opportunity and support
- **AWS Bedrock**: For LLM and embedding infrastructure
- **OpenAI**: For Whisper speech recognition
- **LangChain**: For RAG orchestration framework
- **FAISS**: For efficient vector search
- **Development Team**: For dedication and innovation

---

**Document Version**: 1.0  
**Last Updated**: November 12, 2025  
**Prepared By**: Development Team  
**Status**: Production Ready ✅
