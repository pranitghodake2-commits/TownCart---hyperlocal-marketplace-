# TownCart AI Business Advisor Setup Guide

## Overview
The TownCart AI Business Advisor is a Gemini AI-powered chatbot that provides personalized suggestions for growing Thai businesses on the TownCart hyperlocal marketplace.

## Features

### For Thai Business Owners
- 📚 **Startup Tips**: Get domain-specific advice for launching your business
- 💰 **Pricing Strategy**: AI-recommended pricing for competitive advantage
- 🎉 **Seasonal Campaigns**: Campaign ideas for Thai holidays (Songkran, Loy Krathong, etc.)
- 👥 **Retention Tips**: Strategies to keep customers coming back
- 🎯 **Growth Hacks**: Specific tactics to grow your TownCart presence

### Platform-Specific Advice
The AI advisor provides recommendations on leveraging TownCart features:
- Smart bargaining for price negotiation
- Price locking to secure deals
- Shop following system for customer loyalty
- Notification system for engaged followers
- Pickup and delivery options optimization

## Prerequisites

### 1. Gemini API Key
You'll need a Google Gemini API key to use the AI features.

**Get Your API Key:**
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create new API key in new project"
3. Copy your API key

### 2. Python & Node.js
- Python 3.9+
- Node.js 18+

## Backend Setup

### 1. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

The `google-generativeai` package has been added to requirements.txt

### 2. Configure Environment Variables

Create or update your `.env` file in the backend directory:

```env
# MongoDB Configuration
MONGO_URI=mongodb://localhost:27017/towncart
JWT_SECRET_KEY=your-secret-key-here

# Gemini AI Configuration
GEMINI_API_KEY=your-gemini-api-key-here

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
USE_MOCK_DB=False
```

**Important:** Replace `your-gemini-api-key-here` with your actual Gemini API key

### 3. Start Backend Server
```bash
python run.py
```

The chatbot API endpoints will be available at `http://localhost:5000/api/chatbot/`

## Frontend Setup

### 1. Install Dependencies
```bash
cd frontend
npm install
```

### 2. Start Development Server
```bash
npm run dev
```

### 3. Access the AI Advisor
1. Navigate to `http://localhost:5173` (Vite dev server)
2. Login with your account
3. Click "AI Advisor" or go to `/pages/ai-advisor.html`

## API Endpoints

### 1. General Chat
**POST** `/api/chatbot/chat`
```json
{
    "query": "How can I grow my grocery business?",
    "business_context": {
        "domain": "Grocery",
        "business_name": "My Local Store",
        "experience_level": "Beginner"
    }
}
```

### 2. Get Startup Tips
**GET** `/api/chatbot/startup-tips/{domain}`
- Returns startup tips for a specific product domain

### 3. Get Seasonal Campaigns
**GET** `/api/chatbot/seasonal-campaigns/{domain}`
- Returns campaign ideas for Thai holidays

### 4. Get Pricing Strategy
**POST** `/api/chatbot/pricing-strategy`
```json
{
    "domain": "Grocery",
    "product_type": "Fresh Vegetables",
    "current_market_price": 150
}
```

### 5. Get Retention Tips
**GET** `/api/chatbot/retention-tips`
- Returns customer retention strategies

### 6. Health Check
**GET** `/api/chatbot/health`
- Returns service status

## Features in Detail

### Quick Actions
The AI advisor provides quick action buttons for common requests:
- 📦 Grocery Tips
- 👕 Seasonal Ideas
- 💰 Pricing Strategy
- 👥 Retention Tips

### Advanced Options
Users can specify:
- **Product Domain**: Grocery, Clothing, Electronics, Food & Beverage, Beauty, Home, Sports, etc.
- **Experience Level**: Beginner, Intermediate, Advanced
- **Shop Name**: For personalized advice
- **Current Challenges**: To get targeted solutions

### AI Response Features
The AI provides suggestions that include:
1. **Cultural Context**: Advice specific to Thai business practices
2. **Platform Optimization**: Leveraging TownCart's unique features
3. **Market Knowledge**: Understanding of Thai consumer behavior
4. **Seasonal Awareness**: Holiday and seasonal considerations
5. **Practical Tactics**: Actionable, implementable strategies

## Thai Business Focus

The AI advisor is specialized for Thai market with knowledge of:
- Thai holidays and seasonal events:
  - Songkran (Thai New Year) - April
  - King's Birthday - July & December
  - Loy Krathong - November
  - Christmas & New Year - December/January
  - Back to School - August

- Thai consumer behavior and preferences
- Thai SME growth patterns
- Local competition and market dynamics
- Cultural marketing considerations

## Troubleshooting

### "AI service not configured"
**Solution**: Check that `GEMINI_API_KEY` is set in your `.env` file

### "GEMINI_API_KEY not found in environment variables"
**Solution**: 
1. Create/update `.env` file with your Gemini API key
2. Restart the backend server

### "Failed to generate suggestions"
**Solution**:
1. Check internet connection
2. Verify Gemini API key is valid
3. Check API quota/rate limits at Google AI Studio

### Chat not connecting
**Solution**:
1. Ensure backend is running on `http://localhost:5000`
2. Check CORS configuration (should allow frontend domain)
3. Verify JWT token is valid in localStorage

## Usage Examples

### Example 1: New Grocery Business Owner
```
Input: "I'm starting a grocery business, what should I do first?"
Domain: Grocery
Experience Level: Beginner

AI Response: Provides 5 startup tips specific to Thai grocery market, including:
- Local sourcing strategies
- Pricing for Thai consumers
- How to use TownCart's bargaining feature effectively
- Initial customer acquisition tactics
```

### Example 2: Existing Clothing Shop
```
Input: "Give me Songkran campaign ideas"
Domain: Clothing & Fashion
Experience Level: Intermediate

AI Response: Provides targeted Songkran promotion strategies including:
- Special occasion clothing suggestions
- Seasonal pricing adjustments
- Price locking strategies for holiday promotions
- Customer notification tactics
```

### Example 3: Growth Challenge
```
Input: "I'm not getting enough sales. What can I do?"
Current Challenge: Low traffic
Domain: Food & Beverage

AI Response: Provides growth hacks including:
- Product optimization tips
- Follower engagement strategies
- Bargaining pricing tactics
- Notification system best practices
```

## Security Notes

- API keys are stored in environment variables only
- Sensitive data is never logged or stored in the database
- All chat interactions require JWT authentication
- CORS is configured to restrict requests to authorized origins

## Performance Considerations

- API responses may take 5-10 seconds (Gemini API latency)
- Loading indicators are shown during processing
- Large responses are automatically formatted for readability
- Chat history is stored in browser localStorage for UX

## Future Enhancements

Potential improvements for the AI advisor:
1. Chat history persistence in database
2. Personalized recommendations based on user's shop performance
3. Real-time market analysis integration
4. Multi-language support (Thai, English)
5. AI-powered product recommendations
6. A/B testing suggestions for pricing
7. Competitor analysis insights
8. Image-based product suggestions

## Support

For issues or questions about the AI advisor:
1. Check the troubleshooting section above
2. Verify Gemini API key configuration
3. Check backend logs for detailed error messages
4. Ensure all dependencies are installed
