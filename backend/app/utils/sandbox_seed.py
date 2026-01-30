"""
Sandbox Seed Script for TownCart.
Populates the in-memory mongomock database with sample data.
"""

from datetime import datetime
import bcrypt
from app import mongo

def seed_sandbox_data():
    """Seed the database with sample users, shops, and products."""
    print("Seeding Sandbox Data...")
    
    # 1. Clear existing data (in case of double calls)
    mongo.db.users.drop()
    mongo.db.shops.drop()
    mongo.db.products.drop()
    
    # 2. Create User
    password_hash = bcrypt.hashpw("password123".encode('utf-8'), bcrypt.gensalt())
    
    user_id = mongo.db.users.insert_one({
        'name': 'Demo User',
        'email': 'user@example.com',
        'password_hash': password_hash,
        'role': 'user',
        'followed_shops': [],
        'has_shop': False,
        'created_at': datetime.utcnow()
    }).inserted_id
    
    # 3. Create Shopkeeper
    shopkeeper_id = mongo.db.users.insert_one({
        'name': 'Demo Shopkeeper',
        'email': 'shop@example.com',
        'password_hash': password_hash,
        'role': 'shopkeeper',
        'followed_shops': [],
        'has_shop': True,
        'created_at': datetime.utcnow()
    }).inserted_id
    
    # 4. Create Shop
    shop_id = mongo.db.shops.insert_one({
        'owner_id': shopkeeper_id,
        'shop_name': 'TownCart Demo Shop',
        'domain': 'Grocery',
        'address': '123 Market St, Townsville',
        'phone': '555-0123',
        'followers': [],
        'created_at': datetime.utcnow()
    }).inserted_id
    
    # 5. Create Products
    mongo.db.products.insert_many([
        {
            'shop_id': shop_id,
            'name': 'Fresh Apples',
            'image': None,
            'original_price': 100,
            'bargain_min': 80,
            'bargain_max': 120,
            'max_attempts': 3,
            'discount_percent': 10,
            'created_at': datetime.utcnow()
        },
        {
            'shop_id': shop_id,
            'name': 'Organic Milk',
            'image': None,
            'original_price': 50,
            'bargain_min': 45,
            'bargain_max': 55,
            'max_attempts': 2,
            'discount_percent': 5,
            'created_at': datetime.utcnow()
        }
    ])
    
    print("Sandbox Seeding Complete!")
    print(f"Login with: user@example.com / password123 (User)")
    print(f"Login with: shop@example.com / password123 (Shopkeeper)")
