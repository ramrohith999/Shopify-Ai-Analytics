# Shopify AI Analytics – Take Home Assignment

## Setup Instructions

### Python AI Service

cd ai-service
python3 -m venv venv
source venv/bin/activate
pip install fastapi uvicorn
uvicorn main:app --reload


Rails API:

cd rails-api
bundle install
rails server -p 3000

Architecture Explanation

The system is split into two services to keep responsibilities clear.

Rails API
	•	Acts as a gateway
	•	Validates input
	•	Forwards questions to the AI service
	•	Returns the response
	•	Python AI Service
	•	Contains all agent logic
	•	Understands user intent
	•	Generates ShopifyQL queries
	•	Converts data into business-friendly answers

Shopify OAuth and APIs are mocked to keep the focus on system design and reasoning.

⸻

Agent Flow Description

When a question is received, the agent follows these steps:
	1.	Detects intent (inventory, sales, or customers)
	2.	Plans required metrics and time window
	•	Inventory → last 30 days
	•	Sales → last 7 days
	•	Customers → last 90 days
	3.	Generates a ShopifyQL query
	4.	Executes the query using mocked data
	5.	Explains the result in simple business language

If the question is unclear, the agent asks for clarification.
