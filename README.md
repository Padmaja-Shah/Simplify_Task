# Kuber AI Gold Investment Flow

This project demonstrates a Python (FastAPI) based digital gold investment workflow that uses an LLM (Google Gemini) to interact with users and nudge them toward completing digital gold purchases.

## Setup Instructions

**1. Create and Activate Virtual Environment:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**2. Install Dependencies:**
Ensure that your virtual environment is active, then install the required Python packages:
```bash
pip install -r requirements.txt
```

## Running the Application

**1. Start the Backend Server:**
Run the following command from the root directory of the project:
```bash
uvicorn main:app --reload
```
This will start the FastAPI backend server on **port 8000**.

**2. Access the Chat UI:**
You have two easy ways to view the frontend interface:
- **Option A (Web):** Open your browser and go directly to [http://localhost:8000/](http://localhost:8000/).
- **Option B (File Explorer):** Simply double-click the `index.html` file located in this folder to open it in your default web browser.

**3. Explore API Documentation:**
You can view the interactive Swagger API documentation by navigating to [http://localhost:8000/docs](http://localhost:8000/docs).

## Usage
Simply start typing in the chat interface—any normal response will receive a dynamic answer, but expressing an affirmative desire to buy gold (e.g. "yes", "sure", "okay") will trigger the custom API purchase nudge.
