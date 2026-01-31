/**
 * TownCart AI Chatbot Assistant
 * Handles client-side interactions with the AI chatbot backend
 */

const API_BASE_URL = '/api';

// DOM Elements
const chatMessages = document.getElementById('chatMessages');
const chatInput = document.getElementById('chatInput');
const businessDomain = document.getElementById('businessDomain');
const experienceLevel = document.getElementById('experienceLevel');
const shopName = document.getElementById('shopName');
const currentChallenge = document.getElementById('currentChallenge');
const quickActions = document.getElementById('quickActions');
const navLogout = document.getElementById('navLogout');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    // Check if user is logged in (use same key as api.js: towncart_token)
    const token = localStorage.getItem('towncart_token');
    if (!token) {
        window.location.href = '/pages/login.html';
        return;
    }
    
    // Setup logout
    if (navLogout) {
        navLogout.addEventListener('click', logout);
    }
    
    // Setup chat input
    chatInput.addEventListener('keypress', handleKeyPress);
});

/**
 * Handle Enter key in chat input
 */
function handleKeyPress(event) {
    if (event.key === 'Enter' && !event.shiftKey) {
        event.preventDefault();
        sendMessage();
    }
}

/**
 * Send a message to the chatbot
 */
async function sendMessage() {
    const message = chatInput.value.trim();
    if (!message) return;

    // Display user message
    addMessage(message, 'user');
    chatInput.value = '';
    
    // Show loading indicator
    showLoading();
    
    try {
        // Gather business context
        const businessContext = {
            domain: businessDomain.value || undefined,
            business_name: shopName.value || undefined,
            experience_level: experienceLevel.value || undefined,
            current_challenges: currentChallenge.value || undefined
        };

        // Remove undefined values
        Object.keys(businessContext).forEach(key => 
            businessContext[key] === undefined && delete businessContext[key]
        );

        // Send to backend
        const response = await fetch(`${API_BASE_URL}/chatbot/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${localStorage.getItem('towncart_token')}`
            },
            body: JSON.stringify({
                query: message,
                business_context: Object.keys(businessContext).length > 0 ? businessContext : null
            })
        });

        removeLoading();

        if (!response.ok) {
            throw new Error('Failed to get response from AI');
        }

        const data = await response.json();
        
        if (data.success) {
            addMessage(data.response, 'ai');
        } else {
            addMessage(`Error: ${data.response || 'Unable to process request'}`, 'ai');
        }
    } catch (error) {
        removeLoading();
        console.error('Error:', error);
        addMessage(`Sorry, I encountered an error: ${error.message}. Please make sure the backend is running and GEMINI_API_KEY is configured.`, 'ai');
    }
}

/**
 * Ask a predefined question
 */
async function askQuestion(question) {
    chatInput.value = question;
    await sendMessage();
}

/**
 * Get demand and supply insights based on platform user behavior
 */
async function getDemandSupplyInsights() {
    addMessage('Get demand & supply insights from platform user behavior', 'user');
    showLoading();

    try {
        const domain = businessDomain ? businessDomain.value : null;
        const params = new URLSearchParams();
        if (domain) params.append('domain', domain);
        params.append('days', '30');

        const url = `${API_BASE_URL}/chatbot/demand-supply-insights?${params.toString()}`;
        const response = await fetch(url, {
            method: 'GET',
            headers: {
                'Authorization': `Bearer ${localStorage.getItem('towncart_token')}`
            }
        });

        removeLoading();

        if (!response.ok) {
            throw new Error('Failed to get demand-supply insights');
        }

        const data = await response.json();
        if (data.success) {
            addMessage(data.response, 'ai');
        } else {
            addMessage(`Error: ${data.response || 'Unable to get insights'}`, 'ai');
        }
    } catch (error) {
        removeLoading();
        console.error('Error:', error);
        addMessage(`Error: ${error.message}. Make sure the backend is running and GEMINI_API_KEY is configured.`, 'ai');
    }
}

/**
 * Get startup tips for selected domain
 */
async function getStartupTips() {
    const domain = businessDomain.value;
    if (!domain) {
        alert('Please select a product domain first');
        return;
    }

    addMessage(`Get startup tips for ${domain} domain`, 'user');
    showLoading();

    try {
        const response = await fetch(`${API_BASE_URL}/chatbot/startup-tips/${domain}`, {
            headers: {
                'Authorization': `Bearer ${localStorage.getItem('towncart_token')}`
            }
        });

        removeLoading();

        if (!response.ok) {
            throw new Error('Failed to get startup tips');
        }

        const data = await response.json();
        if (data.success) {
            addMessage(data.response, 'ai');
        } else {
            addMessage(`Error: ${data.response || 'Unable to get tips'}`, 'ai');
        }
    } catch (error) {
        removeLoading();
        console.error('Error:', error);
        addMessage(`Error: ${error.message}`, 'ai');
    }
}

/**
 * Get seasonal campaign ideas
 */
async function getSeasonalCampaigns() {
    const domain = businessDomain.value;
    if (!domain) {
        alert('Please select a product domain first');
        return;
    }

    addMessage(`Get seasonal campaign ideas for ${domain}`, 'user');
    showLoading();

    try {
        const response = await fetch(`${API_BASE_URL}/chatbot/seasonal-campaigns/${domain}`, {
            headers: {
                'Authorization': `Bearer ${localStorage.getItem('towncart_token')}`
            }
        });

        removeLoading();

        if (!response.ok) {
            throw new Error('Failed to get campaign ideas');
        }

        const data = await response.json();
        if (data.success) {
            addMessage(data.response, 'ai');
        } else {
            addMessage(`Error: ${data.response || 'Unable to get campaigns'}`, 'ai');
        }
    } catch (error) {
        removeLoading();
        console.error('Error:', error);
        addMessage(`Error: ${error.message}`, 'ai');
    }
}

/**
 * Get pricing strategy recommendations
 */
async function getPricingStrategy() {
    const domain = businessDomain.value;
    if (!domain) {
        alert('Please select a product domain first');
        return;
    }

    // For demo, ask user for product type
    const productType = prompt('Enter product type (e.g., Fresh Vegetables, T-shirts):');
    if (!productType) return;

    const marketPrice = prompt('Enter current market price (optional):');

    addMessage(`Get pricing strategy for ${productType} in ${domain}`, 'user');
    showLoading();

    try {
        const response = await fetch(`${API_BASE_URL}/chatbot/pricing-strategy`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${localStorage.getItem('towncart_token')}`
            },
            body: JSON.stringify({
                domain: domain,
                product_type: productType,
                current_market_price: marketPrice ? parseFloat(marketPrice) : null
            })
        });

        removeLoading();

        if (!response.ok) {
            throw new Error('Failed to get pricing strategy');
        }

        const data = await response.json();
        if (data.success) {
            addMessage(data.response, 'ai');
        } else {
            addMessage(`Error: ${data.response || 'Unable to get strategy'}`, 'ai');
        }
    } catch (error) {
        removeLoading();
        console.error('Error:', error);
        addMessage(`Error: ${error.message}`, 'ai');
    }
}

/**
 * Get customer retention tips
 */
async function getRetentionTips() {
    addMessage('Get customer retention tips', 'user');
    showLoading();

    try {
        const response = await fetch(`${API_BASE_URL}/chatbot/retention-tips`, {
            headers: {
                'Authorization': `Bearer ${localStorage.getItem('towncart_token')}`
            }
        });

        removeLoading();

        if (!response.ok) {
            throw new Error('Failed to get retention tips');
        }

        const data = await response.json();
        if (data.success) {
            addMessage(data.response, 'ai');
        } else {
            addMessage(`Error: ${data.response || 'Unable to get tips'}`, 'ai');
        }
    } catch (error) {
        removeLoading();
        console.error('Error:', error);
        addMessage(`Error: ${error.message}`, 'ai');
    }
}

/**
 * Add a message to the chat
 */
function addMessage(text, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}`;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    // Parse markdown-like formatting and links
    contentDiv.innerHTML = formatMessage(text);
    
    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);
    
    // Auto scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

/**
 * Format message with basic markdown support
 */
function formatMessage(text) {
    // Convert URLs to links
    text = text.replace(/https?:\/\/[^\s]+/g, '<a href="$&" target="_blank" class="underline">$&</a>');
    
    // Convert **bold** to <strong>
    text = text.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
    
    // Convert *italic* to <em>
    text = text.replace(/\*([^*]+)\*/g, '<em>$1</em>');
    
    // Convert line breaks
    text = text.replace(/\n/g, '<br>');
    
    // Convert numbered lists
    text = text.replace(/^\d+\.\s+/gm, '<br>• ');
    
    // Convert bullet points
    text = text.replace(/^[-*]\s+/gm, '<br>• ');
    
    return text;
}

/**
 * Show loading indicator
 */
function showLoading() {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message ai';
    messageDiv.id = 'loadingIndicator';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'loading';
    contentDiv.innerHTML = '<span></span><span></span><span></span>';
    
    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);
    
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

/**
 * Remove loading indicator
 */
function removeLoading() {
    const loader = document.getElementById('loadingIndicator');
    if (loader) {
        loader.remove();
    }
}

/**
 * Logout user
 */
function logout() {
    localStorage.removeItem('towncart_token');
    localStorage.removeItem('towncart_user');
    window.location.href = '/pages/login.html';
}
