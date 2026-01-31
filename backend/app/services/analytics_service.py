"""
Analytics Service for TownCart
Aggregates platform user behavior data for demand and supply insights.
Used by the AI chatbot to explain demand/supply to shopkeepers.
"""

from datetime import datetime, timedelta
from bson import ObjectId
from collections import defaultdict

from app import mongo
from app.models.order import OrderModel
from app.models.product import ProductModel
from app.models.shop import ShopModel
from app.models.bargain_attempt import BargainAttemptModel
from app.models.price_lock import PriceLockModel


class AnalyticsService:
    """Service for aggregating platform analytics for demand-supply analysis."""

    @staticmethod
    def _get_collection(name):
        """Get MongoDB collection."""
        return mongo.db[name]

    @staticmethod
    def get_platform_demand_supply(days=30):
        """
        Get platform-wide demand and supply metrics based on user behavior.
        
        Demand signals: orders, bargain attempts, price locks, shop follows
        Supply signals: products by domain, shops by domain, pricing
        
        Args:
            days: Look back period in days
        
        Returns:
            dict: Aggregated demand and supply data
        """
        cutoff = datetime.utcnow() - timedelta(days=days)
        
        # --- DEMAND: What users want (user behavior) ---
        
        # Orders: actual purchases (strongest demand signal)
        orders_col = OrderModel.get_collection()
        orders_cursor = orders_col.aggregate([
            {'$match': {'created_at': {'$gte': cutoff}, 'status': {'$ne': 'cancelled'}}},
            {'$lookup': {'from': 'products', 'localField': 'product_id', 'foreignField': '_id', 'as': 'product'}},
            {'$lookup': {'from': 'shops', 'localField': 'shop_id', 'foreignField': '_id', 'as': 'shop'}},
            {'$unwind': '$product'},
            {'$unwind': '$shop'},
            {'$group': {
                '_id': '$shop.domain',
                'order_count': {'$sum': 1},
                'total_revenue': {'$sum': '$total_amount'},
                'avg_order_value': {'$avg': '$total_amount'},
                'unique_customers': {'$addToSet': '$user_id'},
                'delivery_preference': {'$push': '$delivery_type'}
            }},
            {'$project': {
                'domain': '$_id',
                'order_count': 1,
                'total_revenue': 1,
                'avg_order_value': 1,
                'unique_customer_count': {'$size': '$unique_customers'},
                'delivery_preference': 1,
                '_id': 0
            }}
        ])
        orders_by_domain = list(orders_cursor)
        
        # Bargain attempts: interest + price sensitivity (demand intent)
        bargain_col = BargainAttemptModel.get_collection()
        bargain_cursor = bargain_col.aggregate([
            {'$match': {'created_at': {'$gte': cutoff}}},
            {'$lookup': {'from': 'products', 'localField': 'product_id', 'foreignField': '_id', 'as': 'product'}},
            {'$unwind': '$product'},
            {'$lookup': {'from': 'shops', 'localField': 'product.shop_id', 'foreignField': '_id', 'as': 'shop'}},
            {'$unwind': {'path': '$shop', 'preserveNullAndEmptyArrays': True}},
            {'$match': {'shop': {'$ne': None}}},
            {'$group': {
                '_id': '$shop.domain',
                'bargain_count': {'$sum': 1},
                'success_count': {'$sum': {'$cond': [{'$eq': ['$state', 'success']}, 1, 0]}},
                'exhausted_count': {'$sum': {'$cond': [{'$eq': ['$state', 'exhausted']}, 1, 0]}}
            }},
            {'$project': {'domain': '$_id', 'bargain_count': 1, 'success_count': 1, 'exhausted_count': 1, '_id': 0}}
        ])
        bargain_by_domain = list(bargain_cursor)
        
        # Price locks (conversion intent - users ready to buy)
        locks_col = PriceLockModel.get_collection()
        locks_cursor = locks_col.aggregate([
            {'$match': {'created_at': {'$gte': cutoff}}},
            {'$lookup': {'from': 'products', 'localField': 'product_id', 'foreignField': '_id', 'as': 'product'}},
            {'$unwind': '$product'},
            {'$lookup': {'from': 'shops', 'localField': 'product.shop_id', 'foreignField': '_id', 'as': 'shop'}},
            {'$unwind': {'path': '$shop', 'preserveNullAndEmptyArrays': True}},
            {'$match': {'shop': {'$ne': None}}},
            {'$group': {
                '_id': '$shop.domain',
                'lock_count': {'$sum': 1},
                'converted_count': {'$sum': {'$cond': ['$is_converted', 1, 0]}}
            }},
            {'$project': {'domain': '$_id', 'lock_count': 1, 'converted_count': 1, '_id': 0}}
        ])
        locks_by_domain = list(locks_cursor)
        
        # Shop followers (engagement / loyalty interest)
        shops_col = ShopModel.get_collection()
        followers_cursor = shops_col.aggregate([
            {'$match': {'is_active': True}},
            {'$project': {
                'domain': 1,
                'follower_count': {'$size': {'$ifNull': ['$followers', []]}}
            }},
            {'$group': {
                '_id': '$domain',
                'total_followers': {'$sum': '$follower_count'},
                'shop_count': {'$sum': 1}
            }},
            {'$project': {'domain': '$_id', 'total_followers': 1, 'shop_count': 1, '_id': 0}}
        ])
        followers_by_domain = list(followers_cursor)
        
        # --- SUPPLY: What shops offer ---
        
        products_col = ProductModel.get_collection()
        supply_cursor = products_col.aggregate([
            {'$match': {'is_active': True}},
            {'$lookup': {'from': 'shops', 'localField': 'shop_id', 'foreignField': '_id', 'as': 'shop'}},
            {'$unwind': '$shop'},
            {'$group': {
                '_id': '$shop.domain',
                'product_count': {'$sum': 1},
                'shop_count': {'$addToSet': '$shop_id'},
                'avg_original_price': {'$avg': '$original_price'},
                'avg_bargain_min': {'$avg': '$bargain_min'},
                'avg_bargain_max': {'$avg': '$bargain_max'}
            }},
            {'$project': {
                'domain': '$_id',
                'product_count': 1,
                'shop_count': {'$size': '$shop_count'},
                'avg_original_price': {'$round': ['$avg_original_price', 2]},
                'avg_bargain_min': {'$round': ['$avg_bargain_min', 2]},
                'avg_bargain_max': {'$round': ['$avg_bargain_max', 2]},
                '_id': 0
            }}
        ])
        supply_by_domain = list(supply_cursor)
        
        # Merge into a unified view by domain
        domain_keys = set()
        for d in orders_by_domain + bargain_by_domain + locks_by_domain + followers_by_domain + supply_by_domain:
            domain_keys.add(d.get('domain'))
        
        unified = []
        for domain in domain_keys:
            orders = next((x for x in orders_by_domain if x.get('domain') == domain), {})
            bargain = next((x for x in bargain_by_domain if x.get('domain') == domain), {})
            locks = next((x for x in locks_by_domain if x.get('domain') == domain), {})
            followers = next((x for x in followers_by_domain if x.get('domain') == domain), {})
            supply = next((x for x in supply_by_domain if x.get('domain') == domain), {})
            
            unified.append({
                'domain': domain,
                'demand': {
                    'orders_count': orders.get('order_count', 0),
                    'total_revenue': round(orders.get('total_revenue', 0), 2),
                    'avg_order_value': round(orders.get('avg_order_value', 0), 2),
                    'unique_customers': orders.get('unique_customer_count', 0),
                    'delivery_preference': orders.get('delivery_preference', []),
                    'bargain_attempts': bargain.get('bargain_count', 0),
                    'bargain_success_rate': round(
                        100 * bargain.get('success_count', 0) / max(bargain.get('bargain_count', 1), 1), 1
                    ),
                    'price_locks': locks.get('lock_count', 0),
                    'lock_conversion_rate': round(
                        100 * locks.get('converted_count', 0) / max(locks.get('lock_count', 1), 1), 1
                    ),
                    'total_followers': followers.get('total_followers', 0),
                },
                'supply': {
                    'product_count': supply.get('product_count', 0),
                    'shop_count': supply.get('shop_count', 0),
                    'avg_original_price': supply.get('avg_original_price', 0),
                    'avg_bargain_range': f"{supply.get('avg_bargain_min', 0):.0f}-{supply.get('avg_bargain_max', 0):.0f}",
                }
            })
        
        try:
            total_shops = shops_col.count_documents({'is_active': True})
        except Exception:
            total_shops = 0

        return {
            'period_days': days,
            'cutoff_date': cutoff.isoformat(),
            'by_domain': sorted(unified, key=lambda x: x['demand']['orders_count'], reverse=True),
            'totals': {
                'total_orders': sum(o['demand']['orders_count'] for o in unified),
                'total_bargains': sum(o['demand']['bargain_attempts'] for o in unified),
                'total_locks': sum(o['demand']['price_locks'] for o in unified),
                'total_products': sum(o['supply']['product_count'] for o in unified),
                'total_shops': total_shops,
            }
        }

    @staticmethod
    def get_shop_specific_insights(shop_id, days=30):
        """
        Get demand-supply insights for a specific shop (shopkeeper's own shop).
        
        Returns:
            dict: Shop-specific analytics + how it compares to platform
        """
        shop = ShopModel.find_by_id(shop_id)
        if not shop:
            return None
        
        cutoff = datetime.utcnow() - timedelta(days=days)
        shop_oid = shop['_id'] if isinstance(shop['_id'], ObjectId) else ObjectId(shop_id)
        
        # Shop's orders
        orders = OrderModel.find_by_shop(shop_id)
        recent_orders = [o for o in orders if o.get('created_at') and o['created_at'] >= cutoff]
        
        # Shop's products
        products = ProductModel.find_by_shop(shop_id)
        
        # Bargain attempts on shop's products
        product_ids = [p['_id'] for p in products]
        bargain_col = BargainAttemptModel.get_collection()
        shop_bargains = list(bargain_col.find({
            'product_id': {'$in': product_ids},
            'created_at': {'$gte': cutoff}
        }))
        
        # Price locks on shop's products
        locks_col = PriceLockModel.get_collection()
        shop_locks = list(locks_col.find({
            'product_id': {'$in': product_ids},
            'created_at': {'$gte': cutoff}
        }))
        
        # Build shop-specific summary
        total_revenue = sum(o.get('total_amount', o.get('final_price', 0)) for o in recent_orders)
        delivery_prefs = [o.get('delivery_type', 'pickup') for o in recent_orders if o.get('delivery_type')]
        
        bargain_success = sum(1 for b in shop_bargains if b.get('state') == 'success')
        lock_converted = sum(1 for l in shop_locks if l.get('is_converted'))
        
        avg_bargain_offers = []
        for b in shop_bargains:
            for a in b.get('attempts_made', []):
                avg_bargain_offers.append(a.get('price', 0))
        
        return {
            'shop': {
                'name': shop.get('shop_name'),
                'domain': shop.get('domain'),
                'followers_count': len(shop.get('followers', [])),
                'product_count': len(products),
            },
            'demand': {
                'orders_count': len(recent_orders),
                'total_revenue': round(total_revenue, 2),
                'avg_order_value': round(total_revenue / max(len(recent_orders), 1), 2),
                'unique_customers': len(set(o.get('user_id') for o in recent_orders)),
                'delivery_preference': dict((k, delivery_prefs.count(k)) for k in set(delivery_prefs)),
                'bargain_attempts': len(shop_bargains),
                'bargain_success_rate': round(100 * bargain_success / max(len(shop_bargains), 1), 1),
                'price_locks': len(shop_locks),
                'lock_conversion_rate': round(100 * lock_converted / max(len(shop_locks), 1), 1),
                'avg_bargain_offer': round(sum(avg_bargain_offers) / max(len(avg_bargain_offers), 1), 2) if avg_bargain_offers else None,
            },
            'supply': {
                'product_count': len(products),
                'avg_original_price': round(sum(p.get('original_price', 0) for p in products) / max(len(products), 1), 2),
                'avg_bargain_min': round(sum(p.get('bargain_min', 0) for p in products) / max(len(products), 1), 2),
                'avg_bargain_max': round(sum(p.get('bargain_max', 0) for p in products) / max(len(products), 1), 2),
                'product_names': [p.get('name') for p in products[:10]],
            },
            'period_days': days,
        }


analytics_service = AnalyticsService()
