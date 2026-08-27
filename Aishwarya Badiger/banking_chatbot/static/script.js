document.addEventListener('DOMContentLoaded', () => {
    const chatBox = document.getElementById('chat-box');
    const userInput = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');
    const clearBtn = document.getElementById('clear-btn');

    const typingIndicator = document.createElement('div');
    typingIndicator.className = 'typing-indicator message bot-message';
    typingIndicator.innerHTML = `
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
    `;

    const initialMessageHtml = `
        <div class="message bot-message">
            <div class="message-content">
                Hello! Welcome to our Secure Banking Assistant. I can help you with general queries about accounts, cards, loans, and services. How can I assist you today?
            </div>
        </div>
    `;

    function scrollToBottom() {
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    function appendMessage(sender, text) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;
        
        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        contentDiv.textContent = text;
        
        messageDiv.appendChild(contentDiv);
        chatBox.appendChild(messageDiv);
        scrollToBottom();
    }

    function showTyping() {
        chatBox.appendChild(typingIndicator);
        typingIndicator.style.display = 'flex';
        scrollToBottom();
    }

    function hideTyping() {
        typingIndicator.style.display = 'none';
        if (typingIndicator.parentNode === chatBox) {
            chatBox.removeChild(typingIndicator);
        }
    }

    function clearChat() {
        chatBox.innerHTML = initialMessageHtml;
        userInput.value = '';
        scrollToBottom();
    }

    async function sendMessage() {
        const message = userInput.value.trim();
        if (!message) return;

        // Add user message to UI
        appendMessage('user', message);
        userInput.value = '';

        // Show typing animation
        showTyping();

        try {
            const response = await fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ message: message })
            });

            const data = await response.json();
            
            // Add a small delay for realistic feel
            setTimeout(() => {
                hideTyping();
                appendMessage('bot', data.response);
            }, 800);
            
        } catch (error) {
            console.error('Error fetching chat response:', error);
            hideTyping();
            appendMessage('bot', 'Network error. Please try again later.');
        }
    }

    // Event Listeners
    sendBtn.addEventListener('click', sendMessage);

    userInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });

    clearBtn.addEventListener('click', () => {
        if (confirm("Are you sure you want to clear the chat history?")) {
            clearChat();
        }
    });
});
