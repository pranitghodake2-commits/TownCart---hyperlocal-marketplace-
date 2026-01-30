import os
from dotenv import load_dotenv

# Load env and apply sandbox patch before anything else
load_dotenv()
if os.getenv('USE_MOCK_DB', 'False').lower() == 'true':
    print("!!! SANDBOX MODE: ULTIMATE MONKEY-PATCHING !!!")
    import pymongo
    import pymongo.mongo_client
    import flask_pymongo
    import flask_pymongo.wrappers
    import mongomock
    
    # Patch all possible targets
    pymongo.MongoClient = mongomock.MongoClient
    pymongo.mongo_client.MongoClient = mongomock.MongoClient
    flask_pymongo.MongoClient = mongomock.MongoClient
    flask_pymongo.wrappers.MongoClient = mongomock.MongoClient
    
    print("All MongoClient references patched to mongomock.")

from app import create_app, socketio

# Create the Flask application
app = create_app()

# Socket.IO event handlers
@socketio.on('connect')
def handle_connect():
    """Handle client connection."""
    print('Client connected')


@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection."""
    print('Client disconnected')


@socketio.on('join')
def handle_join(data):
    """
    Handle user joining their notification room.
    Users join a room with their user_id to receive notifications.
    """
    from flask_socketio import join_room
    user_id = data.get('user_id')
    if user_id:
        join_room(user_id)
        print(f'User {user_id} joined their notification room')


@socketio.on('leave')
def handle_leave(data):
    """Handle user leaving their notification room."""
    from flask_socketio import leave_room
    user_id = data.get('user_id')
    if user_id:
        leave_room(user_id)
        print(f'User {user_id} left their notification room')


if __name__ == '__main__':
    print("""
    ===================================================
    |                                                 |
    |              TOWNCART                           |
    |         Hyperlocal Marketplace API              |
    |                                                 |
    ===================================================
    
    Server starting at http://localhost:5555
    API Health Check: http://localhost:5555/api/health
    """)
    
    # Run with Socket.IO support (reloader disabled for Sandbox Mode stability)
    socketio.run(app, debug=True, host='127.0.0.1', port=5555, allow_unsafe_werkzeug=True, use_reloader=False)
