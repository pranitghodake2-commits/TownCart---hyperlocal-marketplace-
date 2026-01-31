"""
Chatbot Routes for TownCart
Provides API endpoints for AI chatbot interactions.
"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.services.ai_service import ai_service
from app.services.analytics_service import analytics_service
from app.models.user import UserModel
from app.models.shop import ShopModel

chatbot_bp = Blueprint('chatbot', __name__, url_prefix='/api/chatbot')


@chatbot_bp.route('/chat', methods=['POST'])
@jwt_required(optional=True)
def chat():
    """
    Main chatbot endpoint for general questions and suggestions.
    
    Request body:
    {
        "query": "How can I grow my grocery business?",
        "business_context": {
            "domain": "Grocery",
            "business_name": "My Local Store",
            "experience_level": "Beginner"
        }
    }
    """
    if not ai_service:
        return jsonify({'error': 'AI service not configured'}), 503
    
    data = request.get_json()
    query = data.get('query', '').strip()
    business_context = data.get('business_context', {})
    
    if not query:
        return jsonify({'error': 'Query is required'}), 400
    
    result = ai_service.get_thai_business_suggestions(query, business_context)
    return jsonify(result), 200


@chatbot_bp.route('/startup-tips/<domain>', methods=['GET'])
@jwt_required(optional=True)
def startup_tips(domain):
    """
    Get startup tips for a specific business domain.
    
    Args:
        domain: Product category (Grocery, Clothing, Electronics, etc.)
    """
    if not ai_service:
        return jsonify({'error': 'AI service not configured'}), 503
    
    result = ai_service.get_startup_tips(domain)
    return jsonify(result), 200


@chatbot_bp.route('/seasonal-campaigns/<domain>', methods=['GET'])
@jwt_required(optional=True)
def seasonal_campaigns(domain):
    """
    Get seasonal campaign ideas for Thai holidays.
    
    Args:
        domain: Product category
    """
    if not ai_service:
        return jsonify({'error': 'AI service not configured'}), 503
    
    result = ai_service.get_seasonal_campaign_ideas(domain)
    return jsonify(result), 200


@chatbot_bp.route('/pricing-strategy', methods=['POST'])
@jwt_required(optional=True)
def pricing_strategy():
    """
    Get pricing strategy recommendations.
    
    Request body:
    {
        "domain": "Grocery",
        "product_type": "Fresh Vegetables",
        "current_market_price": 150
    }
    """
    if not ai_service:
        return jsonify({'error': 'AI service not configured'}), 503
    
    data = request.get_json()
    domain = data.get('domain', '').strip()
    product_type = data.get('product_type', '').strip()
    current_market_price = data.get('current_market_price')
    
    if not domain or not product_type:
        return jsonify({'error': 'Domain and product_type are required'}), 400
    
    result = ai_service.get_pricing_strategy(domain, product_type, current_market_price)
    return jsonify(result), 200


@chatbot_bp.route('/retention-tips', methods=['GET'])
@jwt_required(optional=True)
def retention_tips():
    """
    Get customer retention tips specific to TownCart platform.
    """
    if not ai_service:
        return jsonify({'error': 'AI service not configured'}), 503
    
    result = ai_service.get_customer_retention_tips()
    return jsonify(result), 200


@chatbot_bp.route('/demand-supply-insights', methods=['GET', 'POST'])
@jwt_required(optional=True)
def demand_supply_insights():
    """
    Get AI-powered demand and supply analysis based on platform user behavior.
    
    Explains to shopkeepers what demand signals (orders, bargains, locks, followers) 
    and supply signals (products, shops, pricing) mean for their business.
    
    Query params or JSON body:
    - days: Look-back period (default 30)
    - domain: Optional domain to focus on (Grocery, Clothing, etc.)
    
    For shopkeepers with a shop: includes their shop-specific performance comparison.
    """
    if not ai_service:
        return jsonify({'error': 'AI service not configured'}), 503
    
    data = request.get_json() or {}
    days = int(data.get('days') or request.args.get('days', 30))
    domain_filter = (data.get('domain') or request.args.get('domain') or '').strip() or None
    
    # Platform-wide analytics
    platform_analytics = analytics_service.get_platform_demand_supply(days=days)
    
    # Shop-specific analytics if shopkeeper is logged in
    shop_analytics = None
    user_id = get_jwt_identity()
    if user_id:
        user = UserModel.find_by_id(user_id)
        if user and user.get('role') == 'shopkeeper':
            shop = ShopModel.find_by_owner(user_id)
            if shop:
                shop_analytics = analytics_service.get_shop_specific_insights(
                    str(shop['_id']), days=days
                )
                if not domain_filter and shop.get('domain'):
                    domain_filter = shop['domain']
    
    result = ai_service.get_demand_supply_insights(
        platform_analytics=platform_analytics,
        shop_analytics=shop_analytics,
        domain_filter=domain_filter
    )
    
    return jsonify(result), 200


@chatbot_bp.route('/health', methods=['GET'])
def health_check():
    """Health check for chatbot service."""
    status = 'healthy' if ai_service else 'not-configured'
    return jsonify({'status': status}), 200
