# Backend Documentation: Flask API & ML Service
## ScamShield Server-Side Architecture

---

## 🏗️ Backend Overview

### Technology Stack
- **Framework**: Flask 2.3.3 with Blueprint architecture
- **Database**: SQLAlchemy ORM with SQLite
- **AI/ML**: Transformers (Hugging Face), PyTorch, Custom Heuristics
- **API**: RESTful design with CORS support
- **Authentication**: Flask-Login integration
- **Environment**: Python 3.8+ virtual environment

### Project Structure
```
Backend/
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── models/              # Database models
│   │   └── scam.py          # ScamReport model
│   ├── routes/              # API endpoints
│   │   ├── __init__.py      # Blueprint registration
│   │   ├── ml.py            # ML analysis routes
│   │   ├── scam.py          # Report management
│   │   ├── dashboard.py     # Statistics endpoints
│   │   └── auth.py          # Authentication
│   └── ml_service.py        # AI/ML core logic
├── instance/                # Database files
├── run.py                   # Application entry point
├── migrate_db.py           # Database migration
└── requirements.txt        # Dependencies
```

---

## 🧠 AI/ML Service Implementation

### Core ML Architecture
```python
class PhishingDetector:
    """
    Multi-method phishing detection system
    """
    
    Components:
    ├── BERT Neural Network
    │   ├── Model: "ealvaradob/bert-finetuned-phishing"
    │   ├── Tokenizer: BERT-Large-Uncased  
    │   └── Pipeline: Text classification
    │
    ├── Heuristic Engine
    │   ├── Pattern Matching (200+ rules)
    │   ├── Brand Impersonation Detection
    │   ├── URL Analysis Engine
    │   └── Risk Scoring Algorithm
    │
    └── Hybrid Intelligence
        ├── Dynamic Weight Allocation
        ├── Confidence Fusion Logic
        └── Decision Tree Algorithm
```

### BERT Model Integration
```python
def _load_bert_model(self):
    """Load fine-tuned BERT model for phishing detection"""
    
    Model Configuration:
    - Base Model: BERT-Large (340M parameters)
    - Fine-tuning: Phishing-specific dataset
    - Max Tokens: 512 (with truncation)
    - Device: GPU if available, CPU fallback
    
    Performance:
    - Accuracy: 94.2% on test dataset
    - Inference Speed: ~200ms per request
    - Memory Usage: ~2GB GPU / 4GB RAM
    - Confidence Calibration: Sigmoid normalization
```

### Heuristic Detection Engine
```python
def heuristic_detection(self, text: str, url: str = None) -> Dict:
    """
    Advanced rule-based phishing detection
    """
    
    Detection Categories:
    
    1. Brand Impersonation (30+ points)
       - Major brand names in suspicious contexts
       - Domain/path mismatch detection
       - Typosquatting patterns
    
    2. Suspicious Keywords (8+ points each)
       - Urgency indicators: "urgent", "immediate"
       - Action triggers: "click here", "verify"  
       - Financial terms: "account", "payment"
       - Security alerts: "suspended", "unauthorized"
    
    3. URL Analysis (15-25 points)
       - IP addresses vs domains
       - URL shorteners detection
       - Excessive subdomains
       - Suspicious TLDs (.tk, .ml, .ga)
    
    4. Pattern Analysis (10-20 points)
       - Hash-like strings (obfuscation)
       - Multiple login keywords
       - Long query parameters
       - Grammar/spelling errors
    
    Risk Thresholds:
    - High Risk: 35+ points
    - Moderate Risk: 18-34 points  
    - Low Risk: <18 points
```

### Hybrid Analysis Logic
```python
def hybrid_detection(self, text: str, url: str = None) -> Dict:
    """
    Intelligent combination of BERT + Heuristics
    """
    
    Weight Distribution Algorithm:
    
    if bert_confidence > 0.8 and bert_predicts_phishing:
        weights = {"bert": 0.85, "heuristic": 0.15}
        
    elif bert_confidence > 0.75:
        weights = {"bert": 0.75, "heuristic": 0.25}
        
    elif heuristic_score > 60:
        weights = {"bert": 0.60, "heuristic": 0.40}
        
    else:
        weights = {"bert": 0.70, "heuristic": 0.30}
    
    Decision Logic:
    - BERT confident (>70%): Trust BERT prediction
    - Both agree: High confidence result
    - BERT moderate + Heuristic support: Moderate confidence
    - High heuristic score: Override BERT if needed
    - Combined evidence: Boost final scores
```

---

## 🗄️ Database Architecture

### SQLAlchemy Models
```python
class ScamReport(db.Model):
    """
    Comprehensive scam report data model
    """
    
    Schema Design:
    ├── id (Primary Key)
    ├── scam_type (VARCHAR(80)) - Category classification
    ├── description (TEXT) - Detailed report content  
    ├── url (VARCHAR(500)) - Suspicious website URL
    ├── phone_number (VARCHAR(20)) - Phone/SMS fraud
    ├── reporter (VARCHAR(120)) - Reporter identifier
    ├── user_id (VARCHAR(120)) - User tracking
    ├── risk_level (VARCHAR(20)) - Auto-assigned risk
    ├── location (VARCHAR(100)) - Geographic data
    ├── timestamp (DATETIME) - Report creation time
    └── amount_lost (FLOAT) - Financial impact
    
    Relationships:
    - One-to-Many: User → Reports
    - Indexed: timestamp, risk_level, scam_type
    - Constraints: Non-null validation
```

### Migration System
```python
# migrate_db.py - Database schema management

Features:
✅ Automatic column detection
✅ Safe schema migrations  
✅ Rollback capabilities
✅ Data preservation
✅ Version tracking

Migration Process:
1. Schema Analysis: Compare model vs database
2. Column Addition: ALTER TABLE statements
3. Data Migration: Preserve existing records
4. Validation: Verify schema integrity
5. Rollback: Emergency recovery options
```

---

## 🛣️ API Endpoints Architecture

### ML Analysis Routes (`/api/analyze`)
```python
@main.route('/api/analyze', methods=['POST'])
def analyze_content():
    """
    Core AI analysis endpoint
    """
    
    Request Format:
    {
        "text": "Content to analyze",
        "url": "Optional URL",
        "method": "hybrid|bert|heuristic"
    }
    
    Response Format:
    {
        "analysis": {
            "method": "hybrid",
            "riskLevel": "high|moderate|low",
            "riskScore": 85,
            "isPhishing": true,
            "confidence": 0.92,
            "indicators": ["Brand impersonation detected", ...],
            "bertResult": {...},
            "heuristicResult": {...},
            "weights": {"bert": 0.75, "heuristic": 0.25}
        },
        "message": "Content analyzed successfully"
    }
```

### Report Management (`/api/report`)
```python
@main.route('/api/report', methods=['POST'])  
def report_scam():
    """
    Scam report submission endpoint
    """
    
    Request Processing:
    1. Input Validation: Required fields check
    2. Data Sanitization: XSS prevention
    3. Risk Assessment: Auto-categorization
    4. Database Storage: Transaction safety
    5. Response Generation: Confirmation details
    
    Validation Rules:
    - scamType: Required, valid category
    - description: Required, min 10 characters
    - url: Optional, valid URL format
    - phoneNumber: Optional, valid phone format
    - userId: Default to 'anonymous-user'
```

### Dashboard Statistics (`/api/dashboard`)
```python
@main.route('/api/dashboard', methods=['GET'])
def get_dashboard_stats():
    """
    Real-time analytics endpoint
    """
    
    Metrics Calculated:
    ├── Total Reports: COUNT(*)
    ├── Risk Distribution: GROUP BY risk_level
    ├── Recent Activity: Last 7 days trend
    ├── Top Threats: Most common scam_type
    ├── Geographic Data: Location clustering
    └── Time Analysis: Hourly/daily patterns
    
    Caching Strategy:
    - Cache Duration: 5 minutes
    - Cache Key: dashboard_stats_v1
    - Invalidation: On new reports
```

---

## 🔧 Core Flask Configuration

### Application Factory Pattern
```python
def create_app():
    """
    Flask application factory with extensible configuration
    """
    
    Configuration:
    ├── Database: SQLite with migration support
    ├── CORS: React frontend integration  
    ├── Logging: Structured application logs
    ├── Security: XSS/CSRF protection
    ├── Error Handling: Custom error pages
    └── Blueprint Registration: Modular routing
    
    Extensions:
    - SQLAlchemy: ORM and database management
    - Flask-CORS: Cross-origin resource sharing
    - Flask-Login: User session management
    - Werkzeug: WSGI utilities and security
```

### Blueprint Architecture
```python
# routes/__init__.py - Modular route organization

Blueprint Structure:
├── main (Primary blueprint)
├── ML Routes (ml.py)
│   ├── /api/analyze
│   ├── /api/analyze/methods
│   └── /api/analyze/test
├── Report Routes (scam.py)  
│   ├── /api/report
│   ├── /api/reports
│   └── /api/search
├── Dashboard Routes (dashboard.py)
│   └── /api/dashboard
└── Auth Routes (auth.py)
    ├── /api/login
    └── /api/logout

Benefits:
✅ Modular code organization
✅ Easy testing and maintenance  
✅ Scalable route management
✅ Clear separation of concerns
```

---

## 🛡️ Security Implementation

### Input Validation & Sanitization
```python
def validate_analysis_input(data):
    """
    Comprehensive input validation for ML endpoints
    """
    
    Validation Layers:
    1. Schema Validation: Required field checking
    2. Type Validation: String/number format verification  
    3. Length Limits: Prevent DoS attacks
    4. Content Filtering: XSS/injection prevention
    5. Rate Limiting: API abuse protection
    
    Sanitization Rules:
    - HTML Entity Encoding: Prevent XSS
    - SQL Injection Prevention: Parameterized queries
    - Path Traversal Protection: File access controls
    - Unicode Normalization: Character encoding safety
```

### CORS Configuration
```python
# Cross-Origin Resource Sharing setup

CORS(app, 
     origins=['http://localhost:3000'],  # React dev server
     methods=['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'],
     allow_headers=['Content-Type', 'Authorization'],
     supports_credentials=True)

Security Benefits:
✅ Controlled cross-origin access
✅ Credential handling support
✅ Method restriction enforcement  
✅ Header whitelist protection
```

### Error Handling & Logging
```python
@app.errorhandler(500)
def internal_error(error):
    """
    Comprehensive error handling system
    """
    
    Error Processing:
    1. Exception Logging: Detailed stack traces
    2. User Notification: Safe error messages
    3. Database Rollback: Transaction safety
    4. Alerting System: Critical error notifications
    5. Recovery: Graceful degradation
    
    Log Levels:
    - DEBUG: Development diagnostics
    - INFO: Normal operation events
    - WARNING: Potential issues
    - ERROR: Handled exceptions  
    - CRITICAL: System failures
```

---

## ⚡ Performance Optimization

### ML Model Optimization
```python
class ModelOptimization:
    """
    BERT model performance enhancements
    """
    
    Optimization Techniques:
    ├── Model Caching: Keep model in memory
    ├── Batch Processing: Multiple requests together
    ├── GPU Utilization: CUDA acceleration when available
    ├── Token Optimization: Efficient tokenization
    └── Memory Management: Garbage collection tuning
    
    Performance Metrics:
    - Cold Start: 2-3 seconds (model loading)
    - Warm Request: 150-300ms average
    - Memory Usage: 2-4GB depending on device
    - Throughput: 10-50 requests/minute
```

### Database Performance
```python
# Query Optimization Strategies

Indexing:
CREATE INDEX idx_scam_report_timestamp ON scam_report(timestamp);
CREATE INDEX idx_scam_report_risk_level ON scam_report(risk_level);
CREATE INDEX idx_scam_report_scam_type ON scam_report(scam_type);

Query Patterns:
- Pagination: LIMIT/OFFSET for large datasets
- Aggregation: GROUP BY for statistics
- Filtering: WHERE clauses with indexed columns
- Sorting: ORDER BY with proper indexes

Connection Pooling:
- Pool Size: 5-20 connections
- Timeout: 30 seconds
- Overflow: 10 additional connections
- Recycle Time: 1 hour
```

### Caching Strategy
```python
# Multi-layer caching implementation

Cache Layers:
1. Application Cache: In-memory results (5 min TTL)
2. Database Cache: Query result caching (15 min TTL)  
3. Model Cache: ML prediction caching (1 hour TTL)
4. Static Cache: API metadata (24 hour TTL)

Cache Keys:
- Analysis: f"analysis_{hash(text)}_{method}"
- Dashboard: f"dashboard_stats_{date}"
- Reports: f"reports_{user_id}_{page}"

Invalidation Rules:
- New Reports: Clear dashboard cache
- Model Updates: Clear analysis cache
- User Changes: Clear user-specific cache
```

---

## 🧪 Testing & Quality Assurance

### Unit Testing Framework
```python
# pytest-based testing suite

Test Categories:
├── ML Service Tests
│   ├── BERT model integration
│   ├── Heuristic algorithm validation
│   ├── Hybrid logic verification
│   └── Performance benchmarks
│
├── API Endpoint Tests  
│   ├── Request/response validation
│   ├── Error handling scenarios
│   ├── Authentication flows
│   └── Rate limiting behavior
│
├── Database Tests
│   ├── Model validation
│   ├── Migration testing
│   ├── Query performance
│   └── Data integrity checks
│
└── Integration Tests
    ├── End-to-end workflows
    ├── Frontend-backend communication
    ├── External service mocking
    └── Load testing scenarios
```

### Test Coverage Metrics
```python
# Coverage requirements and reporting

Coverage Targets:
- Overall: >85%
- ML Service: >90%  
- API Routes: >95%
- Models: >90%
- Critical Paths: 100%

Testing Commands:
pytest --cov=app --cov-report=html
pytest --cov=app --cov-fail-under=85
pytest -x -v tests/test_ml_service.py
```

---

## 📊 Monitoring & Analytics

### Application Metrics
```python
# Performance monitoring implementation

Key Metrics:
├── Request Metrics
│   ├── Response times (p50, p95, p99)
│   ├── Request rates (req/sec)
│   ├── Error rates (4xx/5xx)
│   └── Concurrent users
│
├── ML Metrics
│   ├── Model inference time
│   ├── Prediction accuracy rates
│   ├── Confidence distributions  
│   └── Method usage statistics
│
├── Database Metrics
│   ├── Query execution time
│   ├── Connection pool usage
│   ├── Lock wait time
│   └── Storage utilization
│
└── System Metrics
    ├── CPU utilization
    ├── Memory usage
    ├── Disk I/O rates
    └── Network throughput
```

### Health Check System
```python
@main.route('/api/health', methods=['GET'])
def health_check():
    """
    Comprehensive system health monitoring
    """
    
    Health Checks:
    ✅ Database connectivity
    ✅ ML model availability  
    ✅ API endpoint responsiveness
    ✅ External service status
    ✅ Resource utilization
    
    Response Format:
    {
        "status": "healthy|degraded|unhealthy",
        "timestamp": "2025-10-04T10:30:00Z",
        "components": {
            "database": "ok",
            "ml_service": "ok", 
            "api": "ok"
        },
        "metrics": {
            "uptime": 3600,
            "requests_processed": 1250,
            "average_response_time": 245
        }
    }
```

---

## 🚀 Deployment Architecture

### Production Configuration
```python
# Production-ready Flask configuration

class ProductionConfig:
    """
    Production environment settings
    """
    
    Configuration:
    ├── Debug: False (security)
    ├── Database: PostgreSQL (scalability)
    ├── Logging: Structured JSON logs
    ├── Security: HTTPS enforcement
    ├── Monitoring: APM integration
    └── Caching: Redis/Memcached
    
    Environment Variables:
    - DATABASE_URL: Production database connection
    - SECRET_KEY: Cryptographic key for sessions
    - ML_MODEL_PATH: Model storage location
    - LOG_LEVEL: Logging verbosity control
    - CACHE_REDIS_URL: Cache server connection
```

### Scaling Considerations
```python
# Horizontal scaling architecture

Scaling Strategy:
├── Load Balancer: Distribute requests across instances
├── Application Servers: Multiple Flask instances
├── Database: Master-slave replication
├── ML Service: Separate microservice deployment
├── Cache Layer: Distributed caching solution
└── Message Queue: Asynchronous task processing

Deployment Options:
- Docker Containers: Consistent environments
- Kubernetes: Container orchestration
- Cloud Services: AWS/GCP/Azure deployment
- CDN: Static asset distribution
- Auto-scaling: Dynamic resource allocation
```

---

*This backend documentation provides comprehensive technical details for the Flask API, ML service implementation, database architecture, and production deployment considerations.*