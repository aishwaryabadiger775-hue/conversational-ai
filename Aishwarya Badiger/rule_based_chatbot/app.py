from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def get_bot_response(user_input):
    user_input = user_input.lower().strip()

    if user_input in ['hi', 'hello', 'hey', 'greetings']:
        return "Hello! How can I help you today?"
    elif user_input in ['how are you?', 'how are you', 'how are things?']:
        return "I'm just a bot, but I'm doing great! How about you?"
    elif 'name' in user_input:
        return "I am RuleBot, your friendly assistant."
    elif user_input in ['help', 'support']:
        return "I can answer basic greetings, tell you my name, or say goodbye. What do you need help with?"
    elif user_input in ['thanks', 'thank you']:
        return "You're welcome!"
    elif user_input in ['bye', 'goodbye', 'see you']:
        return "Goodbye! Have a great day!"
    else:
        return "I'm sorry, I don't understand that. Could you try rephrasing your question?"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    if not user_message:
        return jsonify({'response': "Please send a message."})
    
    bot_response = get_bot_response(user_message)
    return jsonify({'response': bot_response})

if __name__ == '__main__':
    app.run(debug=True)
