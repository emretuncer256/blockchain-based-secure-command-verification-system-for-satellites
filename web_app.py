"""
Web-based GUI for Blockchain Satellite Command System
Flask web application with modern interface
"""

from flask import Flask, render_template, request, jsonify, session
from blockchain import Blockchain
from authentication import AuthenticationSystem
from encryption import EncryptionSystem
from satellite import SatelliteSimulation
import secrets
import time

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Global instances
blockchain = Blockchain()
auth_system = AuthenticationSystem()
encryption_system = EncryptionSystem()
satellite = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    if auth_system.authenticate(username, password):
        session['user'] = username
        return jsonify({
            'success': True,
            'message': f'Welcome, {username}!',
            'user': username
        })
    else:
        return jsonify({
            'success': False,
            'message': 'Invalid credentials'
        }), 401

@app.route('/api/logout', methods=['POST'])
def logout():
    session.pop('user', None)
    return jsonify({'success': True})

@app.route('/api/send_command', methods=['POST'])
def send_command():
    """Handle incoming command requests from authenticated users."""
    if 'user' not in session:
        return jsonify({'success': False, 'message': 'Not authenticated'}), 401
    
    data = request.json
    command = data.get('command')
    user = session['user']
    
    if not command:
        return jsonify({'success': False, 'message': 'Command is required'}), 400
    
    try:
        # Encrypt command
        start_time = time.time()
        encrypted_command = encryption_system.encrypt_command(command)
        
        # Add block to blockchain
        block = blockchain.add_block(command, user)
        
        encryption_time = (time.time() - start_time) * 1000
        
        # Initialize satellite
        global satellite
        if satellite is None:
            satellite = SatelliteSimulation(encryption_system.get_key(), blockchain)
        
        # Verify and execute command
        verification_result = satellite.receive_and_verify_command(encrypted_command, block.hash)
        
        return jsonify({
            'success': True,
            'message': 'Command executed successfully' if verification_result else 'Command verification failed',
            'block': {
                'index': block.index,
                'hash': block.hash,
                'timestamp': block.timestamp,
                'command': command,
                'user': user
            },
            'processing_time': round(encryption_time, 2),
            'verified': verification_result
        })
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/blockchain', methods=['GET'])
def get_blockchain():
    """Retrieve the entire blockchain and its validity status."""
    if 'user' not in session:
        return jsonify({'success': False, 'message': 'Not authenticated'}), 401
    
    blocks = []
    for block in blockchain.chain:
        blocks.append({
            'index': block.index,
            'timestamp': block.timestamp,
            'command': block.command,
            'user': block.user_id,
            'hash': block.hash,
            'previous_hash': block.previous_hash
        })
    
    is_valid = blockchain.is_chain_valid()
    
    return jsonify({
        'success': True,
        'blocks': blocks,
        'total_blocks': len(blocks),
        'is_valid': is_valid
    })

@app.route('/api/verify_blockchain', methods=['POST'])
def verify_blockchain():
    """Verify the integrity and validity of the blockchain."""
    if 'user' not in session:
        return jsonify({'success': False, 'message': 'Not authenticated'}), 401
    
    start_time = time.time()
    is_valid = blockchain.is_chain_valid()
    verification_time = (time.time() - start_time) * 1000
    
    return jsonify({
        'success': True,
        'is_valid': is_valid,
        'total_blocks': len(blockchain.chain),
        'verification_time': round(verification_time, 2)
    })

@app.route('/api/satellite_status', methods=['GET'])
def get_satellite_status():
    """Retrieve the current status and command history of the satellite system."""
    if 'user' not in session:
        return jsonify({'success': False, 'message': 'Not authenticated'}), 401
    
    global satellite
    if satellite is None:
        return jsonify({
            'success': True,
            'status': 'STANDBY',
            'executed_commands': 0,
            'recent_commands': []
        })
    
    recent = []
    for cmd in satellite.executed_commands[-5:]:
        recent.append({
            'command': cmd['command'],
            'user': cmd['user'],
            'timestamp': cmd['timestamp']
        })
    
    return jsonify({
        'success': True,
        'status': satellite.status,
        'executed_commands': len(satellite.executed_commands),
        'recent_commands': recent
    })

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Retrieve statistics about the blockchain and satellite system."""
    if 'user' not in session:
        return jsonify({'success': False, 'message': 'Not authenticated'}), 401
    
    global satellite
    
    return jsonify({
        'success': True,
        'total_blocks': len(blockchain.chain),
        'blockchain_valid': blockchain.is_chain_valid(),
        'satellite_status': satellite.status if satellite else 'STANDBY',
        'commands_executed': len(satellite.executed_commands) if satellite else 0,
        'current_user': session.get('user')
    })

if __name__ == '__main__':
    print("\n" + "="*60)
    print("BLOCKCHAIN SATELLITE COMMAND SYSTEM - WEB INTERFACE")
    print("="*60)
    print("\nStarting web server...")
    print("Open your browser and go to: http://localhost:5000")
    print("\nDefault credentials:")
    print("  Username: admin")
    print("  Password: admin123")
    print("\nPress Ctrl+C to stop the server")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
