# Rule-Based Chatbot with Flask

A clean, modern, and responsive rule-based chatbot built with HTML, CSS, JavaScript, and Flask.

## Prerequisites
- Python 3.8+ installed

## Installation & Setup

1. **Navigate to the project directory:**
   ```bash
   cd rule_based_chatbot
   ```

2. **(Optional but recommended) Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **Mac/Linux:**
     ```bash
     source venv/bin/activate
     ```

4. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   *(Or simply run `pip install flask` since that's the main dependency)*

## Running the Application

1. **Start the Flask server:**
   ```bash
   python app.py
   ```

2. **Open your browser and navigate to:**
   ```
   http://127.0.0.1:5000/
   ```

## Features
- **Frontend:** HTML structure, custom CSS with variables and animations, responsive layout.
- **Backend:** Flask serving HTML and handling API requests via `/chat` endpoint.
- **Interactivity:** JS handles `fetch()` requests, Enter key to send, and auto-scroll.
- **UX:** Animated typing indicator, smooth chat bubbles, modern design.
