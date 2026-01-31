# 🤖 TownCart AI Business Advisor - Quick Start Guide

## What's New?

Your TownCart platform now has a powerful **Gemini AI-powered Business Advisor** that helps Thai entrepreneurs grow their businesses with smart, personalized suggestions!

## ✨ Key Features

### For Users & Shopkeepers
- 📚 **Startup Tips** - Get started the right way
- 💰 **Pricing Strategy** - Find your competitive edge
- 🎉 **Seasonal Campaigns** - Thai holiday promotions (Songkran, Loy Krathong, etc.)
- 👥 **Customer Retention** - Build loyal customer base
- 🎯 **Growth Hacks** - Platform-specific optimization

## 🚀 Quick Setup (3 Steps)

### Step 1: Get Free Gemini API Key
```
1. Go to: https://makersuite.google.com/app/apikey
2. Click "Create new API key in new project"
3. Copy your API key
```

### Step 2: Update Backend Configuration
```bash
cd backend

# Edit or create .env file:
GEMINI_API_KEY=your-api-key-here
MONGO_URI=mongodb://localhost:27017/towncart
JWT_SECRET_KEY=your-secret-key
```

### Step 3: Install & Start
```bash
# Install dependencies
pip install -r requirements.txt

# Start backend (terminal 1)
python run.py

# Start frontend (terminal 2)
cd ../frontend
npm install
npm run dev
```

## 🌐 Access the AI Advisor

After login, you can access from:

1. **Main Page**: Click "Open AI Advisor" button
2. **User Dashboard**: Click "AI Advisor" card
3. **Shopkeeper Dashboard**: Click "AI Advisor" card  
4. **Direct URL**: `http://localhost:5173/pages/ai-advisor.html`

## 💬 How to Use

### Simple Chat
```
User: "How can I grow my grocery business?"

AI: "Here are 5 proven strategies for Thai grocery businesses..."
```

### With Business Context
1. Select **Product Domain** (Grocery, Clothing, etc.)
2. Select **Experience Level** (Beginner, Intermediate, Advanced)
3. Enter your **Shop Name**
4. Describe your **Current Challenge**
5. Ask any question or use quick action buttons

### Quick Actions
- 📦 Grocery Tips
- 👕 Seasonal Ideas
- 💰 Pricing Strategy
- 👥 Retention Tips

## 📊 Advanced Features

### Get Startup Tips
```
Select Domain → Click "Get Startup Tips"
↓
AI provides 5 strategies + implementation plan
```

### Seasonal Campaigns
```
Select Domain → Click "Seasonal Campaigns"
↓
AI provides ideas for Songkran, Loy Krathong, etc.
```

### Pricing Strategy
```
Enter product type → Enter market price (optional)
↓
AI recommends competitive pricing + strategy
```

## 🎯 AI Capabilities

The AI advisor understands:
- ✅ Thai business culture & practices
- ✅ Local market dynamics
- ✅ Consumer behavior in Thailand
- ✅ Thai holidays & seasonal events
- ✅ TownCart platform features
- ✅ Competitive pricing strategies
- ✅ Customer loyalty tactics

## 🔧 API Endpoints (For Developers)

```
POST   /api/chatbot/chat                    - Main chat
GET    /api/chatbot/startup-tips/<domain>   - Startup guidance
GET    /api/chatbot/seasonal-campaigns/<domain> - Campaign ideas
POST   /api/chatbot/pricing-strategy        - Pricing advice
GET    /api/chatbot/retention-tips          - Retention strategies
GET    /api/chatbot/health                  - Service status
```

## 📋 System Requirements

- Python 3.9+
- Node.js 18+
- MongoDB (or use sandbox mode)
- Internet connection (for Gemini API)
- Free Gemini API key

## 📦 What Was Added

### Backend
- `app/services/ai_service.py` - AI engine
- `app/routes/chatbot.py` - API endpoints
- `requirements.txt` - Added google-generativeai

### Frontend
- `pages/ai-advisor.html` - Chat interface
- `src/js/chatbot.js` - Client logic
- Updated dashboards with AI Advisor links

### Documentation
- `AI_ADVISOR_SETUP.md` - Detailed setup guide
- `IMPLEMENTATION_GUIDE.md` - Technical details
- `.env.template` - Configuration template

## ⚠️ Troubleshooting

### "AI service not configured"
→ Add GEMINI_API_KEY to your .env file and restart

### "Cannot connect to backend"
→ Check if `python run.py` is running on localhost:5000

### "Slow responses"
→ Normal (5-10 seconds). Check your internet connection.

### "401 Unauthorized"
→ Login first, check JWT token in browser storage

## 🌍 Supported Domains

- Grocery
- Clothing & Fashion
- Electronics
- Food & Beverage
- Beauty & Personal Care
- Home & Living
- Sports & Fitness
- Other

## 🎉 Experience Levels

- **Beginner** - First time business owners
- **Intermediate** - 1-2 years experience
- **Advanced** - 3+ years experience

## 📞 Support

For issues:
1. Check `.env` file has GEMINI_API_KEY
2. Verify backend is running
3. Check browser console for errors
4. Read `AI_ADVISOR_SETUP.md` for detailed help

## 🚀 What's Next?

Future versions will include:
- Chat history persistence
- Multi-language support (Thai/English)
- Real-time market analytics
- Performance tracking
- AI-powered competitor analysis
- Voice chat interface

---

**Ready to grow? Start chatting with your AI Business Advisor now! 🤖✨**
