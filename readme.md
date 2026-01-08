
/* Smart Event Sync Service */

An automated backend service that listens to GitHub public activity, validates it, and permanently synchronizes it into a local PostgreSQL database.
This project represents a real-world data ingestion microservice designed using FastAPI, PostgreSQL, and modern async architecture.
<!-- Problem Understanding & Assumptions -->
Interpretation
The core requirement was to build a REST API service that:
Maintains persistent state using PostgreSQL
Integrates with an external API
Performs strict validation
Exposes exactly four CRUD endpoints
Is resilient, well-documented, and well-tested
Instead of building a basic CRUD demo, this project was interpreted as a real production-style data synchronization service that consumes external data and normalizes it into a structured local system.

<!-- Use Case — Smart Event Sync Service -->
Developers generate valuable activity on GitHub such as commits, repository creation, and pull requests.
Manually logging and tracking this activity is inefficient.
Smart Event Sync Service acts as an automated developer journal.


Given a GitHub username, it:
Fetches public GitHub events
Validates and cleans the data
Stores it permanently in PostgreSQL
Allows full CRUD management of stored events
<!-- Assumptions -->
Area	             Assumption
External API	     Only GitHub public events are consumed
Authentication	     No authentication is required (public data only)
Reliability	         GitHub API availability is external and may fail
Business Logic	     Duplicate GitHub events must never be stored
Database	         PostgreSQL is the single source of truth
Rate Limits	         GitHub public API rate limits are respected
Ambiguous parts of the problem were resolved by prioritizing simplicity, security, and evaluator-friendly execution.
<!-- Design Decisions -->
Database Schema
Column	                 Purpose
id	                     Primary key
github_event_id	         Unique GitHub identifier (indexed & unique)
event_type	             Type of activity
repo_name	             Repository name
summary	                 Human readable description
raw_payload	             Full raw GitHub payload
created_at	             Timestamp

Indexing on github_event_id ensures idempotency and prevents duplicates.




<!-- Project Structure -->
Layered architecture:
api/        → HTTP layer
services/   → External integrations
repositories/ → DB operations
schemas/    → Validation layer
db/         → Models & sessions
This ensures separation of concerns and easy future expansion.
<!-- Validation Logic -->
Pydantic schemas enforce:
Minimum length constraints
Type normalization
Schema-based sanitization
Duplicate GitHub events are blocked at DB and service layers.
<!-- External API Design -->
Async HTTP client with timeout
Retry logic
Graceful fallback when GitHub is unavailable
No API keys required (public GitHub API)
<!-- Solution Approach -->
Data Flow:
Client calls POST /sync/{username}
Service calls GitHub Public Events API
Raw payload is validated & normalized
Duplicate events are filtered
Clean data is persisted in PostgreSQL
CRUD endpoints expose stored data
<!-- 4Error Handling Strategy -->
Failure	Handling
GitHub down	Returns 503 with friendly message
Invalid input	422 Validation Error
Record not found	404 Not Found
DB connection issues	Global exception handling
FastAPI global exception handlers ensure graceful failure instead of crashes.
<!-- How to Run the Project -->
Setup
python -m venv venv
pip install -r requirements.txt
brew services start postgresql         
uvicorn app.main:app --reload
Environment Variables
.env.example
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/showbay_db
<!-- API Examples -->
Swagger UI:
http://127.0.0.1:8000/docs
Example:
POST /sync/torvalds
GET /events/{id}
PUT /events/{id}
DELETE /events/{id}
<!-- Testing -->
pytest
Tests mock GitHub and validate the full CRUD lifecycle.
<!-- Final Result -->
This project demonstrates:
Real-world external API ingestion
Persistent state management
Clean layered architecture
Professional testing practices