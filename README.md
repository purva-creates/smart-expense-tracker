# Smart Expense Tracker

A full-stack expense tracking web app with AI-powered auto-categorization and a spending insights dashboard.

## Features
- Add expenses with amount, description, and date
- Automatic category prediction using the Groq API (Llama 3.1)
- Persistent storage with SQLite
- Spending insights dashboard with category-wise breakdown and total spend

## Tech Stack
- **Backend:** Python, Flask
- **Database:** SQLite
- **AI:** Groq API (llama-3.1-8b-instant) for expense categorization
- **Frontend:** HTML, CSS, Jinja2 templating

## Setup

1. Clone the repository:
git clone https://github.com/YOUR_USERNAME/smart-expense-tracker.git
cd smart-expense-tracker

2. Create and activate a virtual environment:
python -m venv venv
venv\Scripts\activate   # Windows

3. Install dependencies:
pip install -r requirements.txt

4. Create a `.env` file in the project root:
GROQ_API_KEY=your_groq_api_key_here

5. Run the app:
python app.py

6. Open `http://127.0.0.1:5000` in your browser.

## How it works
When a user adds an expense, the description is sent to the Groq API, which classifies it into one of seven predefined categories (Food, Travel, Shopping, Bills, Entertainment, Health, Other). This removes the need for manual category selection while keeping categorization consistent.
