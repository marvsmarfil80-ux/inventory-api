Inventory API

A simple FastAPI-based Inventory Management API with Products and Categories, built with JSON file persistence.

Part of my AI Automation Developer roadmap — Phase 3 (FastAPI Backend).

Features
Full CRUD for Products and Categories
Product-Category relationship via category_id
Filter products by category name (?category=electronics)
Low-stock detection endpoint
Dedicated stock adjustment endpoint (restock / sale)
Category delete protection (blocks delete if products are still linked)
Webhook notifications: automatically sends a POST request to a configured webhook URL whenever a product's stock drops to or below its low-stock threshold
Tech Stack
Python 3
FastAPI
Pydantic
requests (for outgoing webhook calls)
JSON file storage (no database yet — that's Phase 4)
Project Structure
inventory_api/
├── main.py          # FastAPI routes
├── models.py         # Pydantic models
├── storage.py        # JSON read/write logic
├── webhook.py        # Sends low-stock alert notifications
├── data/
│   ├── products.json
│   └── categories.json
├── requirements.txt
└── README.md
Webhook Notifications

When a product's quantity is adjusted via PATCH /products/{id}/stock and the resulting quantity is at or below the product's low_stock_threshold, the API automatically sends a POST request to a configured webhook URL with a JSON payload:

json
{
  "event": "low_stock_alert",
  "product_id": 1,
  "product_name": "Wireless Mouse",
  "current_quantity": 4,
  "threshold": 5
}

This was tested locally using webhook.site as a mock receiving endpoint. In a real deployment, this could point to a Slack/Discord webhook, or an automation platform like n8n.

The webhook URL is currently set directly in webhook.py. In a production setup, this would instead be loaded from an environment variable (.env file) rather than hardcoded.

Setup & Run
bash
# 1. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the API
uvicorn main:app --reload

Then open http://127.0.0.1:8000/docs for the interactive Swagger UI.

Endpoints
Method	Path	Description
POST	/categories	Create a category
GET	/categories	List all categories
GET	/categories/{id}	Get a single category
DELETE	/categories/{id}	Delete a category (blocked if in use)
POST	/products	Create a product
GET	/products	List products (optional ?category=)
GET	/products/low-stock	List products below stock threshold
GET	/products/{id}	Get a single product
PUT	/products/{id}	Update a product
PATCH	/products/{id}/stock	Adjust stock quantity
DELETE	/products/{id}	Delete a product
Next Steps
Migrate JSON storage to a real database using SQLAlchemy (Phase 4)
Move webhook URL to environment variables instead of hardcoding
Add pagination to list endpoints
Add authentication