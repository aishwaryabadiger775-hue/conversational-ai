import re
import os
import google.generativeai as genai
from flask import current_app

def get_bot_response(user_message):
    message = user_message.lower().strip()
    
    # 1. Greetings / Welcome
    if re.search(r'\b(hello|hi|hey|greetings|start)\b', message):
        return "Hello! Welcome to our Banking Assistant. How can I help you today?"
    
    # Security/Sensitive information check
    elif any(word in message for word in ['password', 'otp', 'cvv', 'pin ']):
        return "SECURITY ALERT: We will never ask for your password, PIN, CVV, or OTP. Please do not share this information here or with anyone else."

    # General Banking Intents
    elif "open" in message and "account" in message:
        return "To open a new account, you can visit your nearest branch with your KYC documents (Aadhaar, PAN card) and two passport-size photographs, or apply online through our website."
        
    elif "savings account" in message:
        return "A savings account helps you save money while earning a modest interest. It is ideal for daily banking needs and building a corpus."
        
    elif "current account" in message:
        return "Current accounts are designed for businesses and professionals. They offer unlimited transactions but typically do not earn interest."
        
    elif "minimum balance" in message or "mab" in message:
        return "The Minimum Average Balance (MAB) depends on your account type and branch location (Metro, Urban, Semi-Urban, or Rural). Please check our website for specific details."
        
    elif "balance" in message:
        return "To check your account balance, please use our Mobile Banking app, Internet Banking portal, or give a missed call from your registered mobile number."
        
    elif "deposit" in message:
        return "You can deposit cash or cheques at any of our branches or Cash Deposit Machines (CDMs) available 24/7."
        
    elif "withdraw" in message:
        return "You can withdraw cash using your Debit Card at any ATM, or by visiting a branch with a withdrawal slip or cheque."
        
    elif "atm service" in message or "atm" in message:
        return "You can use your debit card at an ATM to withdraw cash, check your balance, change your PIN, and request a mini-statement."
        
    elif "debit card" in message:
        return "Your debit card allows you to withdraw cash at ATMs and make online or POS purchases directly from your bank account."
        
    elif "credit card" in message:
        return "We offer a variety of credit cards with lifestyle, travel, and cashback benefits. You can apply online or at a branch based on your eligibility."
        
    elif "pin" in message and ("reset" in message or "change" in message or "forgot" in message):
        return "You can reset your ATM/Debit card PIN at any of our ATMs, through Internet Banking, or via the Mobile Banking app."
        
    elif "internet banking" in message or "net banking" in message:
        return "Internet banking allows you to manage your accounts, transfer funds, and pay bills online securely. You can register for it on our website."
        
    elif "mobile banking" in message or "app" in message:
        return "Our Mobile Banking app is available on iOS and Android. It provides all banking services securely on your smartphone."
        
    elif "upi" in message:
        return "UPI allows you to make instant bank-to-bank payments using a mobile device 24/7. You can link your account to any UPI app."
        
    elif "neft" in message:
        return "National Electronic Funds Transfer (NEFT) is a nation-wide payment system facilitating one-to-one funds transfer, operating in batches."
        
    elif "rtgs" in message:
        return "Real-Time Gross Settlement (RTGS) is meant for large value transactions (minimum ₹2 Lakhs) which are processed continuously in real-time."
        
    elif "imps" in message:
        return "Immediate Payment Service (IMPS) provides robust & real time fund transfer which offers an instant, 24X7, interbank electronic fund transfer service."
        
    elif "transfer" in message or "send money" in message:
        return "You can transfer funds using NEFT, RTGS, IMPS, or UPI through our digital banking channels or by visiting a branch."
        
    elif "cheque" in message or "checkbook" in message:
        return "You can request a new cheque book via Internet Banking, Mobile Banking, ATM, or at your home branch."
        
    elif "loan" in message:
        return "We provide information about different loan products (Home, Auto, Personal, Education). Please contact the bank for current eligibility, interest rates, and terms."
        
    elif "interest rate" in message:
        return "Interest rates vary by product (Savings, FD, Loans) and change periodically. Please check our official website for the latest rates."
        
    elif "fixed deposit" in message or "fd" in message:
        return "Fixed Deposits (FD) offer guaranteed returns at a fixed interest rate for a specific tenure. You can open an FD online or at a branch."
        
    elif "recurring deposit" in message or "rd" in message:
        return "Recurring Deposits (RD) allow you to save a fixed amount every month and earn interest similar to FDs."
        
    elif "problem" in message and "transaction" in message:
        return "If you are facing issues with a transaction, please note down the reference number and contact our customer support immediately."
        
    elif "failed" in message or "declined" in message:
        return "For failed transactions where the amount was deducted, the money is usually auto-refunded within 3-5 working days. If not, please raise a dispute."
        
    elif "customer support" in message or "customer care" in message or "contact" in message or "help" in message:
        return "You can reach our 24/7 customer support via our toll-free number on our website, or by visiting your nearest branch."
        
    elif "working hour" in message or "timing" in message:
        return "Our standard branch timings are 10:00 AM to 4:00 PM, Monday to Friday, and on the 1st, 3rd, and 5th Saturdays of the month."
        
    elif "branch" in message or "locate" in message:
        return "You can locate the nearest branch or ATM using the 'Locate Us' feature on our website or mobile app."
        
    elif re.search(r'\b(bye|goodbye|exit|close)\b', message):
        return "Thank you for contacting our Banking Assistant. Have a great day!"

    # Fallback to Gemini if API key is present
    api_key = current_app.config.get('GEMINI_API_KEY')
    if api_key:
        try:
            genai.configure(api_key=api_key)
            # You can set a system prompt in generation_config or just prepend it to the prompt
            model = genai.GenerativeModel('gemini-pro')
            prompt = f"You are a helpful and professional banking assistant chatbot. A user asks: '{user_message}'. Provide a concise, helpful banking-related response."
            response = model.generate_content(prompt)
            return response.text
        except Exception as e:
            return "Sorry, I couldn't process your request right now. Please try asking about ATM, UPI, loans, deposits, cards, or account services."
    else:
        return "Sorry, I couldn't understand your question. Please try asking about ATM, UPI, loans, deposits, cards, or account services."
