async function sendMessage() {
    const input = document.getElementById('user-input');
    const messagesContainer = document.querySelector('.chat-window');
    const text = input.value.trim();
    
    if (!text) return;

    // Add User Message
    addMessage(text, 'user');
    input.value = '';

    // Add a temporary "Typing..." indicator
    const typingId = 'typing-' + Date.now();
    const typingDiv = document.createElement('div');
    typingDiv.id = typingId;
    typingDiv.className = 'message bot-message';
    typingDiv.innerHTML = `<div class="message-bubble"><i>Bot is thinking...</i></div>`;
    messagesContainer.appendChild(typingDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;

    try {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({message: text, language: 'en'})
        });
        const data = await response.json();
        
        // Remove typing indicator and add real response
        document.getElementById(typingId).remove();
        addMessage(data.message, 'bot');
        
    } catch (e) {
        document.getElementById(typingId).remove();
        addMessage("Connection error. Please try again.", 'bot');
    }
}

function addMessage(content, sender) {
    const container = document.querySelector('.chat-window');
    const div = document.createElement('div');
    div.className = `message ${sender}-message`;
    div.innerHTML = `<div class="message-bubble">${content}</div>`;
    container.appendChild(div);
    container.scrollTop = container.scrollHeight;
}