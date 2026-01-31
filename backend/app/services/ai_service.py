"""
AI Service for TownCart Chatbot
Provides Gemini AI-powered suggestions for growing Thai businesses on the platform.
"""

import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()


class AIService:
    """Service for AI-powered chatbot interactions using Google Gemini."""
    
    def __init__(self):
        """Initialize Gemini AI with API key from environment."""
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-pro')
        
        # System context for Thai business suggestions
        self.system_context = """
You are an expert business consultant specialized in helping Thai entrepreneurs and small business owners 
grow their presence on TownCart - a hyperlocal marketplace platform.

Your expertise includes:
1. Thai SME (Small and Medium Enterprise) growth strategies
2. Local market optimization and community engagement
3. Digital marketing for Thai businesses
4. Product pricing strategies for the Thai market
5. Customer retention and loyalty programs
6. Seasonal promotions specific to Thailand
7. Thai consumer behavior and preferences

TownCart Platform Features you should recommend:
- Domain-based product categorization (Grocery, Clothing, Electronics, etc.)
- Smart bargaining feature for price negotiation
- Price locking to secure deals
- Shop following system for customer loyalty
- Order management and tracking
- Notification system for follower engagement
- Pickup and delivery options

When providing suggestions:
1. Be culturally sensitive to Thai business practices
2. Consider local Thai holidays and seasons
3. Provide actionable, practical advice
4. Use examples relevant to Thai market
5. Suggest using TownCart features to maximize growth
6. Include specific tactics for attracting local Thai customers
7. Mention best practices for Thai e-commerce success

Always respond in a friendly, encouraging manner and provide concrete, implementable suggestions.
"""
    
    def get_thai_business_suggestions(self, query, business_context=None):
        """
        Get AI suggestions for growing Thai business on TownCart.
        
        Args:
            query (str): User's question or request for suggestions
            business_context (dict): Optional context about the user's business
                - domain (str): Product category (Grocery, Clothing, Electronics, etc.)
                - business_name (str): Name of the shop
                - experience_level (str): Beginner, Intermediate, Advanced
        
        Returns:
            str: AI-generated suggestions and advice
        """
        try:
            # Build enhanced prompt with business context
            if business_context:
                context_str = self._format_business_context(business_context)
                full_prompt = f"{self.system_context}\n\nBusiness Context:\n{context_str}\n\nUser Question/Request:\n{query}"
            else:
                full_prompt = f"{self.system_context}\n\nUser Question/Request:\n{query}"
            
            # Get response from Gemini
            response = self.model.generate_content(full_prompt)
            
            if response.text:
                return {
                    'success': True,
                    'response': response.text,
                    'status': 'completed'
                }
            else:
                return {
                    'success': False,
                    'response': 'Unable to generate suggestions. Please try again.',
                    'status': 'error'
                }
        
        except Exception as e:
            return {
                'success': False,
                'response': f'Error: {str(e)}',
                'status': 'error'
            }
    
    def get_startup_tips(self, business_domain):
        """
        Get AI-powered startup tips for a specific business domain.
        
        Args:
            business_domain (str): Product category (Grocery, Clothing, Electronics, etc.)
        
        Returns:
            str: AI-generated startup tips
        """
        prompt = f"""
        {self.system_context}
        
        A new Thai entrepreneur is starting a business in the {business_domain} domain on TownCart.
        
        Please provide:
        1. Top 5 startup tips for this domain in Thailand
        2. How to optimize their shop on TownCart for this category
        3. Initial pricing strategy recommendations
        4. How to attract first customers
        5. First month action plan
        
        Make it practical and actionable.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return {
                'success': True,
                'response': response.text,
                'domain': business_domain
            }
        except Exception as e:
            return {
                'success': False,
                'response': f'Error generating tips: {str(e)}'
            }
    
    def get_seasonal_campaign_ideas(self, business_domain):
        """
        Get seasonal campaign ideas for Thai holidays and events.
        
        Args:
            business_domain (str): Product category
        
        Returns:
            dict: Seasonal campaign suggestions
        """
        prompt = f"""
        {self.system_context}
        
        Generate seasonal marketing and promotional campaign ideas for a {business_domain} business 
        in Thailand on TownCart platform.
        
        Include campaigns for:
        1. Songkran (Thai New Year) - April
        2. King's Birthday - July & December
        3. Loy Krathong - November
        4. Christmas & New Year - December/January
        5. Back to School - August
        6. Valentine's Day variations popular in Thailand
        
        For each campaign provide:
        - Suggested promotions and discounts
        - How to use TownCart features (price locking, bargaining, notifications)
        - Expected sales uplift
        - Target customer segments
        """
        
        try:
            response = self.model.generate_content(prompt)
            return {
                'success': True,
                'response': response.text,
                'domain': business_domain
            }
        except Exception as e:
            return {
                'success': False,
                'response': f'Error generating campaign ideas: {str(e)}'
            }
    
    def get_pricing_strategy(self, business_domain, product_type, current_market_price=None):
        """
        Get AI recommendations for pricing strategy.
        
        Args:
            business_domain (str): Product category
            product_type (str): Specific product type
            current_market_price (float): Current market rate (optional)
        
        Returns:
            dict: Pricing strategy recommendations
        """
        price_context = f"Current market price: ฿{current_market_price}" if current_market_price else "No market price provided"
        
        prompt = f"""
        {self.system_context}
        
        A Thai business selling {product_type} in the {business_domain} category needs pricing strategy advice.
        {price_context}
        
        Please provide:
        1. Recommended price range for competitive advantage
        2. How to use TownCart's bargaining feature strategically
        3. Price locking strategy for customer retention
        4. Volume discount recommendations
        5. Seasonal pricing adjustments
        6. Tips to maximize profit while staying competitive
        
        Consider Thai consumer behavior and local market conditions.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return {
                'success': True,
                'response': response.text,
                'product_type': product_type,
                'domain': business_domain
            }
        except Exception as e:
            return {
                'success': False,
                'response': f'Error generating pricing strategy: {str(e)}'
            }
    
    def get_demand_supply_insights(self, platform_analytics, shop_analytics=None, domain_filter=None):
        """
        Explain demand and supply to shopkeepers using actual platform user behavior data.
        
        Args:
            platform_analytics (dict): Platform-wide demand/supply metrics from AnalyticsService
            shop_analytics (dict): Optional shop-specific metrics for the logged-in shopkeeper
            domain_filter (str): Optional domain to focus on (e.g. Grocery, Clothing)
        
        Returns:
            dict: AI-generated explanation with actionable insights
        """
        import json
        
        demand_supply_context = """
You are an expert business analyst for TownCart, a hyperlocal Thai marketplace. Your task is to explain 
DEMAND and SUPPLY to shopkeepers based on REAL platform user behavior data. Help them understand what 
users want (demand) vs what shops offer (supply) so they can improve their business.

DEMAND signals (what users want - from their behavior on the platform):
- Orders: Actual purchases - strongest demand signal
- Bargain attempts: User interest + price sensitivity (users trying to negotiate)
- Bargain success rate: How often users get acceptable prices
- Price locks: Conversion intent - users who locked a price (ready to buy)
- Lock conversion rate: Locks that became orders
- Shop followers: Engagement and loyalty interest

SUPPLY signals (what shops offer):
- Products per domain: How many products in each category
- Shops per domain: Competition level
- Average pricing: Original price, bargain ranges

Explain in plain Thai-friendly English. Be actionable: tell shopkeepers what the data means and how 
to improve. Consider Thai market context.
"""
        
        data_summary = f"""
Platform Analytics (last {platform_analytics.get('period_days', 30)} days):
{json.dumps(platform_analytics, indent=2, default=str)}
"""
        
        if shop_analytics:
            data_summary += f"""

Shop-specific Analytics (your shop: {shop_analytics.get('shop', {}).get('name', 'N/A')}):
{json.dumps(shop_analytics, indent=2, default=str)}
"""
        
        if domain_filter:
            data_summary += f"""

Focus domain for analysis: {domain_filter}
"""
        
        prompt = f"""
{demand_supply_context}

{data_summary}

Please provide:
1. DEMAND overview: What do platform users want? Which domains have strongest demand? What do bargain rates and lock conversion tell us about user behavior?
2. SUPPLY overview: What are shops offering? Where is there oversupply or undersupply?
3. DEMAND vs SUPPLY: Where is demand high but supply low (opportunity)? Where is supply high but demand low (saturation)?
4. Actionable recommendations: Specific tips for the shopkeeper based on this data. If shop-specific data is provided, compare their performance to platform averages.
5. Thai market context: Any Thailand-specific insights (e.g. delivery preference, bargaining culture, seasonal patterns).

Write in clear, friendly language. Use bullet points for readability. Include specific numbers from the data.
"""
        
        try:
            response = self.model.generate_content(prompt)
            return {
                'success': True,
                'response': response.text,
                'has_shop_data': shop_analytics is not None,
                'domain_filter': domain_filter
            }
        except Exception as e:
            return {
                'success': False,
                'response': f'Error generating demand-supply insights: {str(e)}',
                'has_shop_data': False
            }
    
    def get_customer_retention_tips(self):
        """
        Get AI recommendations for customer retention on TownCart.
        
        Returns:
            dict: Customer retention strategy
        """
        prompt = f"""
        {self.system_context}
        
        Provide comprehensive customer retention strategies for Thai businesses on TownCart.
        
        Focus on:
        1. Leveraging the "Follow Shop" feature
        2. Effective use of the notification system
        3. Loyalty programs tailored to Thai consumers
        4. Building community and repeat customers
        5. Handling bargaining to build relationships
        6. Seasonal engagement tactics
        7. Customer service excellence for Thai market
        
        Provide 10 specific, actionable tactics.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return {
                'success': True,
                'response': response.text
            }
        except Exception as e:
            return {
                'success': False,
                'response': f'Error generating retention tips: {str(e)}'
            }
    
    @staticmethod
    def _format_business_context(context):
        """Format business context into a readable string."""
        formatted = []
        
        if context.get('business_name'):
            formatted.append(f"Business Name: {context['business_name']}")
        
        if context.get('domain'):
            formatted.append(f"Product Domain: {context['domain']}")
        
        if context.get('experience_level'):
            formatted.append(f"Experience Level: {context['experience_level']}")
        
        if context.get('current_challenges'):
            formatted.append(f"Current Challenges: {context['current_challenges']}")
        
        if context.get('target_customers'):
            formatted.append(f"Target Customers: {context['target_customers']}")
        
        if context.get('monthly_revenue'):
            formatted.append(f"Monthly Revenue: ฿{context['monthly_revenue']}")
        
        return "\n".join(formatted)


# Initialize AI service
try:
    ai_service = AIService()
except ValueError as e:
    print(f"Warning: {e}")
    ai_service = None
