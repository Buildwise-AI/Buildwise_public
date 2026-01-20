from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import os

# Add the parent directory to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Retrieval import setup_vector_store, query_method
from RAG_LLM import query_llm
from firebase_config import db
import uuid
import datetime

app = Flask(__name__)


CORS(app, 
     resources={r"/*": {"origins": "*"}},
     supports_credentials=True,
     allow_headers=["Content-Type", "Authorization"],
     methods=["GET", "POST", "OPTIONS"])

vec = setup_vector_store()

def generate_session_id():
    """Generate a new session ID for each connection."""
    return str(uuid.uuid4())

@app.route('/start_session', methods=['GET'])
def start_session():
    """Generate a new session ID for a new user."""
    session_id = generate_session_id()
    
    # Create a new session document in Firestore
    current_time = datetime.datetime.now()
    db.collection('sessions').document(session_id).set({
        'created_at': current_time,
        'last_updated': current_time
    })
    
    return jsonify({'session_id': session_id})


@app.route('/query', methods=['POST'])
def query():
    print("Query received")
    data = request.json
    user_query = data.get('query', '')
    session_id = data.get('session_id', '')

    if not session_id:
        return jsonify({'error': 'Session ID is required'}), 400

    # Retrieve ranked results
    ranked_results = query_method(vec, user_query)

    # Call LLM
    final_response_content = query_llm(user_query, ranked_results)

    # Store the interaction in Firestore
    current_time = datetime.datetime.now()
    interaction_data = {
        'timestamp': current_time,
        'query': user_query,
        'response': final_response_content
    }
    
    # Add interaction to the session's subcollection
    session_ref = db.collection('sessions').document(session_id)
    session_ref.collection('interactions').add(interaction_data)
    
    # Update last_updated timestamp
    session_ref.update({'last_updated': current_time})

    # Return response to the user
    response = {
        'session_id': session_id,
        'query': user_query,
        'answer': final_response_content
    }
    return jsonify(response)

@app.route('/get_session_logs/<session_id>', methods=['GET'])
def get_session_logs(session_id):
    """Retrieve logs for a specific session."""
    try:
        # Get session document
        session_ref = db.collection('sessions').document(session_id)
        session = session_ref.get()
        
        if not session.exists:
            return jsonify({'error': 'Session not found'}), 404
            
        # Get all interactions for the session
        interactions = session_ref.collection('interactions').order_by('timestamp').stream()
        
        # Format the logs
        session_data = session.to_dict()
        logs = {
            'session_id': session_id,
            'created_at': session_data.get('created_at'),
            'last_updated': session_data.get('last_updated'),
            'interactions': []
        }
        
        for interaction in interactions:
            interaction_data = interaction.to_dict()
            logs['interactions'].append({
                'timestamp': interaction_data.get('timestamp'),
                'query': interaction_data.get('query'),
                'response': interaction_data.get('response')
            })
            
        return jsonify(logs)
        
    except Exception as e:
        return jsonify({'error': f'Error retrieving logs: {str(e)}'}), 500

@app.route('/test_firebase', methods=['GET'])
def test_firebase():
    try:
        # Try to create a test document
        test_ref = db.collection('test').document('test_connection')
        test_ref.set({
            'timestamp': datetime.datetime.now(),
            'status': 'success'
        })
        return jsonify({
            'status': 'success',
            'message': 'Successfully connected to Firebase!'
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Firebase connection failed: {str(e)}'
        }), 500

@app.route('/', methods=['GET'])
def home():
    return jsonify({'message': 'Welcome to the RAG API'})

# Export the Flask application
app = app

# if __name__ == '__main__':
#     app.run(debug=True)
