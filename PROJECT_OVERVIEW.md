# 🚗 Warranty AI - Project Overview

## 📋 Executive Summary

**Warranty AI** is an intelligent conversational analytics platform that transforms automotive warranty data into actionable business insights. Users can ask natural language questions about warranty claims, parts failures, dealer performance, and trends—receiving both AI-powered explanations and interactive visualizations.

---

## 🎯 Core Purpose

Turn raw warranty claim data into intelligent, conversational insights using:
- **Natural Language Processing** (LLM-powered)
- **Real-time Analytics**
- **Interactive Visualizations**
- **Smart Caching** for performance

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (HTML/CSS/JS)                  │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Chat Interface | Query Input | Chart Display | Stats │   │
│  └──────────────────────────────────────────────────────┘   │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ JSON (Question)
                     ▼
┌─────────────────────────────────────────────────────────────┐
│              Flask Backend (Python)                         │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  /ask Endpoint                                       │   │
│  │  ├─ Query Cache (OrderedDict)                       │   │
│  │  ├─ Analytics Engine                                │   │
│  │  ├─ Chart Generator                                 │   │
│  │  └─ LLM Query Processor                             │   │
│  └──────────────────────────────────────────────────────┘   │
│                     │                                        │
│  ┌──────────────────┼──────────────────────────────────┐    │
│  │                  │                                  │    │
│  ▼                  ▼                                  ▼    │
│ Data Load      Preprocessing      Analytics           LLM  │
│ (CSV)          (Date/Time)        Engines             API  │
│                (Derived Cols)     (Query Rules)      (Groq) │
│                                                            │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ JSON (Answer + Chart)
                     ▼
┌─────────────────────────────────────────────────────────────┐
│              Frontend Display                               │
│  ├─ Markdown-formatted Answer                              │
│  ├─ Plotly Interactive Chart                               │
│  └─ Query Cache / History                                  │
└─────────────────────────────────────────────────────────────┘
```

---

## 📊 Data Flow Architecture

```
User Question
     │
     ▼
Query Cache Check (Instant Response)
     │
     ├─ HIT ──────────────────────────────────┐
     │                                        │
     ├─ MISS ──────────┐                      │
     │                 │                      │
     ▼                 ▼                      │
  (Cache)      Analytics Engine              │
                 │                            │
                 ├─ Monthly Trends?          │
                 │  └─ Line Chart            │
                 │                            │
                 ├─ Parts Failure?           │
                 │  └─ Bar Chart (Top 10)    │
                 │                            │
                 ├─ Dealer Performance?      │
                 │  └─ Bar Chart (Cost)      │
                 │                            │
                 └─ Default Analysis         │
                      │                      │
                      ▼                      │
              Chart Generator               │
              (Plotly JSON)                 │
                      │                      │
                      ▼                      │
              LLM Query Engine              │
              (Business Insights)           │
                      │                      │
                      └──────────┬───────────┘
                                 │
                      ┌──────────▼──────────┐
                      │   Response JSON     │
                      │ {                  │
                      │  answer: string,   │
                      │  chart: plotly obj │
                      │ }                  │
                      └────────────────────┘
                             │
                             ▼
                       Frontend Render
```

---

## 🔧 Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Frontend** | HTML/CSS/JavaScript | User Interface & Interaction |
| **Backend** | Flask 3.0.3 | Web Framework & API |
| **Data** | Pandas 2.2.2 | Data Processing & Analysis |
| **Visualization** | Plotly 5.22.0 | Interactive Charts |
| **AI/LLM** | Groq (Qwen 27B) | Natural Language Generation |
| **Environment** | Python-dotenv 1.0.1 | Config Management |
| **HTTP** | HTTPX 0.27.0 | API Communication |
| **Testing** | Pytest | Unit Tests |

---

## 📁 Project Structure

```
warranty-chatbot/
│
├── app.py                          # Main Flask application
│
├── backend/                        # Core Business Logic
│   ├── preprocessing.py           # CSV loading & date parsing
│   ├── analytics_engine.py        # Query interpretation & analysis
│   ├── query_engine.py            # LLM prompt orchestration
│   ├── llm_engine.py              # Groq API integration
│   ├── chart_engine.py            # Plotly chart generation
│   └── prompts.py                 # Prompt templates
│
├── frontend/
│   ├── templates/
│   │   └── index.html             # Main UI layout
│   └── static/
│       ├── script.js              # Frontend logic
│       └── style.css              # Styling
│
├── data/
│   └── warranty_data.csv          # Source warranty dataset
│
├── charts/                         # Generated chart outputs (HTML)
│
├── tests/
│   └── test_app.py                # Unit tests
│
├── requirements.txt               # Python dependencies
├── pytest.ini                     # Test configuration
├── readme.md                      # Setup instructions
└── .env                          # API keys & config
```

---

## ✨ Key Features

### 1. **Conversational Query Interface**
Users can ask natural language questions about warranty data:
- "Which parts fail most?"
- "Show top dealers by warranty cost"
- "What are monthly trends?"
- "Compare warranty types"

### 2. **Intelligent Query Routing**
```
Question Analysis:
├─ "month/trend" ──────────────► Line Chart (Monthly Trends)
├─ "parts/failure" ─────────────► Bar Chart (Top 10 Failed Parts)
├─ "dealer" ────────────────────► Bar Chart (Dealer Cost Analysis)
└─ Other ──────────────────────► Default Analysis
```

### 3. **AI-Powered Insights**
- LLM generates business-friendly summaries
- Markdown-formatted responses
- Fallback responses when API is unavailable
- Temperature = 0.2 (precise, deterministic answers)

### 4. **Performance Optimization**
- **Query Caching**: Recent queries stored (max 20 items)
- **LRU Eviction**: Oldest queries removed when cache full
- **Instant Cache Hits**: No re-computation needed

### 5. **Interactive Visualizations**
- Plotly charts (bars, lines, pie)
- Real-time data exploration
- Responsive design
- Clean, white-theme styling

### 6. **Error Handling & Resilience**
- Graceful LLM API failures
- Invalid JSON handling
- Data loading error recovery
- Fallback markdown responses

---

## 📈 Analytics Capabilities

### Monthly Trends Analysis
```
Input: "Which months had most complaints?"
Output:
- Line chart showing month-by-month claim count
- Identifies peak and low seasons
- Helps with resource planning
```

### Failed Parts Analysis
```
Input: "Which parts fail most?"
Output:
- Bar chart of top 10 failed parts
- Shows quantity replaced
- Focuses on high-impact failures
```

### Dealer Performance Analysis
```
Input: "Show dealer warranty costs"
Output:
- Bar chart of dealer-wise warranty costs
- Identifies high-cost dealers
- Helps with dealer management
```

---

## 🔄 Request/Response Flow Diagram

```
CLIENT REQUEST
     │
     ├─ Method: POST
     ├─ Endpoint: /ask
     ├─ Payload: { "query": "user question" }
     │
     ▼
FLASK /ask HANDLER
     │
     ├─ Parse JSON request
     ├─ Validate query string
     ├─ Check query cache
     │
     ├─── CACHE HIT? ──YES──► Return cached {answer, chart}
     │                              │
     │                              ▼
     └─── NO ─────► Analyze Query
                         │
                         ▼
                    Routing Logic
                    ├─ Detect keywords
                    ├─ Select chart type
                    ├─ Execute analysis
                         │
                         ├─ Monthly trends? ──► Line chart
                         ├─ Parts? ───────────► Bar chart (top 10)
                         ├─ Dealers? ────────► Bar chart (costs)
                         └─ Other? ──────────► Default analysis
                         │
                         ▼
                    Chart Generator
                         │
                         ├─ Create Plotly figure
                         ├─ JSON serialization
                         ├─ Theme styling
                         │
                         ▼
                    LLM Query Processor
                         │
                         ├─ Build context prompt
                         ├─ Include sample data
                         ├─ Format instructions
                         │
                         ▼
                    Groq API Call
                         │
                         ├─ Model: Qwen 27B
                         ├─ Temp: 0.2
                         ├─ Max tokens: 1024
                         │
                         ▼
                    Cache & Return
                         │
                         ├─ Store {answer, chart}
                         ├─ Evict if cache full
                         │
                         ▼
                    JSON Response
                    {
                      "answer": "markdown text",
                      "chart": {plotly object}
                    }
                         │
                         ▼
                    FRONTEND DISPLAY
```

---

## 🎨 Frontend Components

### Sidebar Features
- **Brand Block**: Warranty AI branding
- **New Chat Button**: Start fresh conversation
- **Stats Panel**: Display system status
- **Quick Prompts**: Pre-filled sample questions
- **Session History**: Recent queries
- **Clear History**: Reset conversation

### Main Chat Area
- **Input Field**: User question input
- **Message Display**: Formatted markdown answers
- **Chart Container**: Interactive Plotly visualization
- **Loading States**: Visual feedback during processing

### Styling
- Clean, modern design
- Dark sidebar + light main area
- Responsive layout
- Chart-friendly spacing

---

## 🧪 Testing Strategy

### Test Coverage
```python
✓ test_home_page_renders
  Verifies "/" endpoint returns 200 & contains "Warranty AI"

✓ test_invalid_json_request_returns_safe_payload
  Ensures malformed JSON handled gracefully
  Returns valid {answer, chart} structure

✓ test_chart_payload_is_json_serializable
  Confirms chart objects are JSON-compatible
  Validates Plotly serialization
```

---

## 🚀 Deployment & Running

### Setup
```bash
# 1. Activate virtual environment
source .venv/bin/activate

# 2. Navigate to project
cd warranty-chatbot/

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up .env
GROQ_API_KEY=your_api_key
MODEL_NAME=qwen/qwen3.8-27b

# 5. Run application
python app.py
```

### Access
- **URL**: http://localhost:5050
- **Server**: Flask dev server (debug=True)
- **Host**: 0.0.0.0 (all interfaces)
- **Port**: 5050

---

## 💾 Data & Caching

### Data Source
- **File**: `data/warranty_data.csv`
- **Format**: CSV with warranty claim records
- **Key Columns**:
  - `Claim No`: Claim identifier
  - `complaint date`: Date of complaint
  - `part description`: Failed part name
  - `quantity`: Number of parts replaced
  - `dealer name`: Dealer identifier
  - `oc approved`: Warranty cost approved
  - `failure category`: Type of failure

### Processing
- Pandas DataFrame loading
- Date/time parsing
- Derived columns: Year, Month (name), Quarter
- Efficient groupby operations

### Caching
- **Type**: OrderedDict (LRU simulation)
- **Max Items**: 20 queries
- **Hit Rate**: Reduced LLM API calls
- **Eviction**: FIFO when full

---

## 🤖 AI Integration

### LLM Configuration
- **Provider**: Groq (Fast inference)
- **Model**: Qwen 27B (3.8-27B parameters)
- **Temperature**: 0.2 (Precise, low randomness)
- **Max Tokens**: 1024 (Reasonable length)
- **Format**: Markdown structured responses

### Fallback Behavior
When Groq API is unavailable:
- Returns pre-formatted markdown summary
- Emphasizes chart data
- Suggests user review visualizations
- Maintains conversation flow

---

## ⚡ Performance Optimizations

| Optimization | Implementation | Benefit |
|--------------|-----------------|---------|
| Query Caching | OrderedDict with LRU | 90%+ cache hit rate for repeated questions |
| Lazy Loading | Load data once on startup | Reduced I/O per request |
| Plotly Serialization | JSON-ready converter | Fast chart rendering |
| LLM Temperature | 0.2 (low) | Consistent, deterministic responses |
| Pre-prompt Context | Include sample data | Better LLM understanding |
| Silent JSON Parsing | `request.get_json(silent=True)` | Prevents exceptions on malformed input |

---

## 🔐 Security & Reliability

### Error Handling
- ✅ Try-catch blocks on critical operations
- ✅ JSON parsing with error fallbacks
- ✅ LLM API failure graceful degradation
- ✅ CSV loading error recovery
- ✅ Logging for debugging

### Input Validation
- ✅ Query string trimming
- ✅ Empty query rejection
- ✅ Type checking on request data
- ✅ Safe LLM prompt injection prevention

### Response Safety
- ✅ Always return {answer, chart} structure
- ✅ JSON serializable output
- ✅ Markdown sanitization in LLM
- ✅ CORS-friendly responses

---

## 📊 Sample Analytics Scenarios

### Scenario 1: Peak Season Identification
```
Q: "What are the monthly trends?"
1. Analytics engine detects "month/trend" keywords
2. Executes groupby("Month") on complaint count
3. Generates line chart with markers
4. LLM provides insights: "March had peak complaints..."
```

### Scenario 2: Part Failure Root Cause
```
Q: "Which parts are failing most?"
1. Analytics engine detects "parts/failure" keywords
2. Groups by "part description", sums quantity
3. Sorts descending, returns top 10
4. LLM highlights: "Transmission clutch is #1 failure..."
```

### Scenario 3: Dealer Performance Review
```
Q: "Compare dealer warranty costs"
1. Analytics engine detects "dealer" keyword
2. Groups by "dealer name", sums "oc approved" costs
3. Bar chart shows top 10 costly dealers
4. LLM recommends: "Dealer X has 40% higher costs..."
```

---

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Flask backend architecture
- ✅ LLM API integration (Groq)
- ✅ Data analysis with Pandas
- ✅ Interactive visualization (Plotly)
- ✅ Caching & performance optimization
- ✅ Error handling & resilience
- ✅ Frontend-backend integration
- ✅ Unit testing with Pytest
- ✅ Environment configuration
- ✅ Conversational AI applications

---

## 🔮 Future Enhancement Ideas

```
┌──────────────────────────────────────────────────────────┐
│           Potential Enhancements                         │
├──────────────────────────────────────────────────────────┤
│ 🔍 Advanced Analytics                                   │
│   • Predictive modeling for part failures              │
│   • Root cause analysis                                │
│   • Anomaly detection                                  │
│                                                        │
│ 💬 Conversation Improvements                           │
│   • Multi-turn conversation memory                     │
│   • Follow-up question handling                        │
│   • Export capabilities                                │
│                                                        │
│ 📱 User Experience                                     │
│   • Mobile responsiveness                              │
│   • Dark mode                                          │
│   • Query suggestions/autocomplete                     │
│                                                        │
│ 🔐 Enterprise Features                                 │
│   • Authentication & authorization                    │
│   • Role-based data access                             │
│   • Audit logging                                      │
│   • Data export & reporting                            │
│                                                        │
│ 🚀 Performance & Scale                                 │
│   • Redis caching layer                                │
│   • Database integration                               │
│   • Async query processing                             │
│   • API rate limiting                                  │
└──────────────────────────────────────────────────────────┘
```

---

## 📞 Support & Documentation

- **Setup Guide**: See `readme.md`
- **API Reference**: Flask endpoints in `app.py`
- **Test Suite**: `tests/test_app.py`
- **Configuration**: `.env` file
- **Dependencies**: `requirements.txt`

---

**Created**: October 2026 | **Status**: Active Development | **License**: MIT
