# EcoMarket Automation API 🌿📦

## Description
**EcoMarket S.A.C.** is a Hybrid Supply Chain and Logistics Management platform. This project features a RESTful API built with Python and FastAPI, designed to automate inventory control and streamline dispatch orders for both eco-friendly and traditional product lines.

Developed as a systems engineering project, it showcases clean software architecture, layered design patterns, and dynamic template rendering.

## Key Features
* 🛒 **Order Dispatch Management:** Real-time processing of outbound customer orders, allowing multiple items per dispatch.
* 📦 **Warehouse Replenishment:** Automated inventory entry forms for updating product IDs, stock quantities, and unit prices.
* 🌱 **Dynamic Product Catalog:** Quick-search panel (by name or ID) displaying live stock levels and pricing for sustainable products.

## Architecture & Tech Stack
* **Backend:** Python, FastAPI, Uvicorn.
* **Frontend:** HTML5, CSS3, Jinja2 Templates.
* **ORM & Database:** SQLAlchemy (`infrastructure` & `database.py`).
* **Design Pattern:** Layered Architecture (`api` / `domain` / `infrastructure`).

## Installation & Local Setup

1. Clone this repository:
   ```bash
   git clone [https://github.com/GusGus220/EcoMarket-API.git](https://github.com/GusGus220/EcoMarket-API.git)
   Create and activate a virtual environment:
   python -m venv .venv
# On Windows use:
.venv\Scripts\activate
# On macOS/Linux use:
source .venv/bin/activate
Install the dependencies:
pip install -r requirements.txt
python main.py
Access the application by navigating to http://localhost:8000 in your web browser.
