"""
TownCart Flask Application Factory
This module initializes and configures the Flask application.
"""

import os
from dotenv import load_dotenv

# Load environment variables early
load_dotenv()

# Determine if we should use Sandbox Mode (Mock DB)
USE_MOCK_DB = os.getenv('USE_MOCK_DB', 'False').lower() == 'true'

if USE_MOCK_DB:
    print("!!! ENABLING SANDBOX MODE (MOCK DATABASE) !!!")
    try:
        import pymongo
        import mongomock
        # Monkey-patch MongoClient to use mongomock
        pymongo.MongoClient = mongomock.MongoClient
        print("Mocking Successful: pymongo.MongoClient is now mongomock.MongoClient")
    except ImportError:
        print("ERROR: mongomock or pymongo not found. Running without mock.")

from flask import Flask, jsonify
from flask_pymongo import PyMongo
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from flask_socketio import SocketIO

# Initialize extensions
mongo = PyMongo()
jwt = JWTManager()
socketio = SocketIO(async_mode='threading')


def create_app():
    """
    Application factory function.
    Creates and configures the Flask application.
    """
    app = Flask(__name__)
    
    # Configuration
    app.config['MONGO_URI'] = os.getenv('MONGO_URI', 'mongodb://localhost:27017/towncart')
    app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'dev-secret-key')
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = 86400  # 24 hours
    app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'uploads')
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
    
    # Ensure upload folder exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Initialize extensions with app
    mongo.init_app(app)
    jwt.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    socketio.init_app(app, cors_allowed_origins="*", async_mode='threading')
    
    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.shops import shops_bp
    from app.routes.products import products_bp
    from app.routes.bargain import bargain_bp
    from app.routes.orders import orders_bp
    from app.routes.notifications import notifications_bp
    from app.routes.chatbot import chatbot_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(shops_bp, url_prefix='/api/shops')
    app.register_blueprint(products_bp, url_prefix='/api/products')
    app.register_blueprint(bargain_bp, url_prefix='/api/bargain')
    app.register_blueprint(orders_bp, url_prefix='/api/orders')
    app.register_blueprint(notifications_bp, url_prefix='/api/notifications')
    app.register_blueprint(chatbot_bp)
    
    # Health check route
    @app.route('/api/health')
    def health_check():
        return jsonify({'status': 'healthy', 'message': 'TownCart API is running'})
    
    # Global error handlers to ensure JSON responses
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Endpoint not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({'error': 'Internal server error. Please check if MongoDB is running.'}), 500
    
    @app.errorhandler(Exception)
    def handle_exception(e):
        # Log the error
        app.logger.error(f'Unhandled exception: {str(e)}')
        return jsonify({'error': f'Server error: {str(e)}'}), 500
    
    if USE_MOCK_DB:
        from app.utils.sandbox_seed import seed_sandbox_data
        with app.app_context():
            seed_sandbox_data()
            
    return app
