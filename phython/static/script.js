// API base URL
const API_BASE = '';

// DOM Elements
const voiceBtn = document.getElementById('voiceBtn');
const videoBtn = document.getElementById('videoBtn');
const webBtn = document.getElementById('webBtn');
const videoQuery = document.getElementById('videoQuery');
const webQuery = document.getElementById('webQuery');
const statusText = document.getElementById('statusText');
const commandText = document.getElementById('commandText');
const statusIndicator = document.getElementById('statusIndicator');
const pulse = statusIndicator.querySelector('.pulse');

// Update status display
function updateStatus(status, isListening = false, isError = false) {
    statusText.textContent = status;
    
    // Update pulse indicator
    pulse.classList.remove('listening', 'error');
    if (isListening) {
        pulse.classList.add('listening');
    } else if (isError) {
        pulse.classList.add('error');
    }
}

// Update last command
function updateCommand(command) {
    commandText.textContent = command || '-';
}

// Show notification
function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${type === 'success' ? '#28a745' : type === 'error' ? '#dc3545' : '#667eea'};
        color: white;
        padding: 15px 25px;
        border-radius: 10px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        z-index: 1000;
        animation: slideIn 0.3s ease-out;
    `;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease-out';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

// Poll status
function pollStatus() {
    fetch(`${API_BASE}/api/status`)
        .then(response => response.json())
        .then(data => {
            updateStatus(data.status, data.is_listening);
            if (data.last_command) {
                updateCommand(data.last_command);
            }
        })
        .catch(error => {
            console.error('Error fetching status:', error);
        });
}

// Start polling status every 2 seconds
setInterval(pollStatus, 2000);

// Voice command handler
voiceBtn.addEventListener('click', async () => {
    try {
        voiceBtn.disabled = true;
        voiceBtn.classList.add('listening');
        voiceBtn.querySelector('.btn-text').textContent = 'Listening...';
        updateStatus('Listening for command...', true);
        
        const response = await fetch(`${API_BASE}/api/voice-command`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        const data = await response.json();
        
        if (data.success) {
            updateStatus(data.status);
            updateCommand(data.command || data.query || '');
            showNotification('Command executed successfully!', 'success');
            
            if (data.query) {
                updateCommand(`${data.command}: ${data.query}`);
            }
        } else {
            updateStatus(data.status || 'Error occurred', false, true);
            showNotification(data.error || 'Failed to process command', 'error');
        }
    } catch (error) {
        updateStatus('Error: ' + error.message, false, true);
        showNotification('Failed to connect to server', 'error');
        console.error('Error:', error);
    } finally {
        voiceBtn.disabled = false;
        voiceBtn.classList.remove('listening');
        voiceBtn.querySelector('.btn-text').textContent = 'Start Listening';
    }
});

// Video search handler
videoBtn.addEventListener('click', async () => {
    const query = videoQuery.value.trim();
    
    if (!query) {
        showNotification('Please enter a video search query', 'error');
        return;
    }
    
    try {
        videoBtn.disabled = true;
        updateStatus(`Searching YouTube for: ${query}`);
        
        const response = await fetch(`${API_BASE}/api/search-video`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ query })
        });
        
        const data = await response.json();
        
        if (data.success) {
            updateStatus(data.status);
            updateCommand(`Video: ${query}`);
            showNotification('YouTube search opened!', 'success');
            videoQuery.value = '';
        } else {
            updateStatus(data.status || 'Error occurred', false, true);
            showNotification(data.error || 'Failed to search video', 'error');
        }
    } catch (error) {
        updateStatus('Error: ' + error.message, false, true);
        showNotification('Failed to connect to server', 'error');
        console.error('Error:', error);
    } finally {
        videoBtn.disabled = false;
    }
});

// Web search handler
webBtn.addEventListener('click', async () => {
    const query = webQuery.value.trim();
    
    if (!query) {
        showNotification('Please enter a web search query', 'error');
        return;
    }
    
    try {
        webBtn.disabled = true;
        updateStatus(`Searching Google for: ${query}`);
        
        const response = await fetch(`${API_BASE}/api/search-web`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ query })
        });
        
        const data = await response.json();
        
        if (data.success) {
            updateStatus(data.status);
            updateCommand(`Search: ${query}`);
            showNotification('Google search opened!', 'success');
            webQuery.value = '';
        } else {
            updateStatus(data.status || 'Error occurred', false, true);
            showNotification(data.error || 'Failed to search web', 'error');
        }
    } catch (error) {
        updateStatus('Error: ' + error.message, false, true);
        showNotification('Failed to connect to server', 'error');
        console.error('Error:', error);
    } finally {
        webBtn.disabled = false;
    }
});

// Allow Enter key to trigger searches
videoQuery.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        videoBtn.click();
    }
});

webQuery.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        webBtn.click();
    }
});

// Add CSS animations for notifications
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

