# Banking Rule-Based Chatbot

A secure, modern, and responsive rule-based banking chatbot built with HTML, CSS, JavaScript, and Flask.

## Features
- **30+ Predefined Banking Topics:** Covers accounts, loans, cards, transactions, and support.
- **Security Check:** Detects and warns against sharing sensitive information like PINs, OTPs, or passwords.
- **Modern UI:** Clean, responsive design with chat bubbles, typing indicators, and animations.
- **Interactive:** Supports "Enter" key to send, clear chat functionality, and auto-scrolling.

## Prerequisites
- Python 3.8+ installed

## Installation & Setup

1. **Navigate to the project directory:**
   ```bash
   cd banking_chatbot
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
   http://127.0.0.1:5001/
   ```
   *(Note: It uses port 5001 to avoid conflicts with other standard Flask apps on 5000)*

## Sample Questions You Can Ask

Here are some topics the chatbot understands:
- "How do I open an account?"
- "What is the minimum balance required?"
- "Tell me about savings accounts."
- "What are the ATM services available?"
- "I lost my debit card, how to reset PIN?"
- "What is UPI and how to use it?"
- "Information about Home Loans."
- "My transaction failed, what should I do?"
- "What are the bank working hours?"
- "I want to apply for a credit card."

## Security Features

The chatbot includes a security interceptor. If a user types:
**Input:** "My password is 1234" or "My OTP is 5544"
**Output:** "SECURITY ALERT: We will never ask for your password, PIN, CVV, or OTP. Please do not share this information here or with anyone else."

## How the Rule-Based System Works

This chatbot does not use Artificial Intelligence or Large Language Models (LLMs). Instead, it relies on a **Rule-Based System**:
1. The user's input is captured and sent to the Flask backend via an AJAX `fetch()` request.
2. The Python backend converts the text to lowercase for easier matching.
3. It runs through a series of `if/elif` statements checking for specific keywords or phrases (e.g., `if "loan" in message:`).
4. When it finds the first matching keyword, it returns the predefined static response for that topic.
5. If no keywords match, it falls back to a default "Sorry, I couldn't understand..." message.
