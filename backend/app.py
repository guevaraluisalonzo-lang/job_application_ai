from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import sys
sys.path.append('..')
from job_bot import JobApplicationBot
import threading

app = Flask(__name__)
CORS(app)

bot_instance = None

@app.route('/api/apply', methods=['POST'])
def apply_job():
    global bot_instance
    data = request.json
    url = data.get('url')
    
    if not url:
        return jsonify({'error': 'URL required'}), 400
    
    try:
        bot_instance = JobApplicationBot()
        thread = threading.Thread(target=bot_instance.apply_to_job, args=(url,))
        thread.start()
        
        return jsonify({'message': 'Application started', 'status': 'processing'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/config', methods=['GET', 'POST'])
def config():
    if request.method == 'POST':
        data = request.json
        with open('../.env', 'w') as f:
            f.write(f"OPENAI_API_KEY={data.get('apiKey', '')}\n")
            f.write(f"USER_NAME={data.get('name', '')}\n")
            f.write(f"USER_EMAIL={data.get('email', '')}\n")
            f.write(f"USER_PHONE={data.get('phone', '')}\n")
            f.write(f"USER_LINKEDIN={data.get('linkedin', '')}\n")
            f.write(f"USER_RESUME_PATH={data.get('resumePath', '')}\n")
        
        return jsonify({'message': 'Config saved'})
    
    from dotenv import load_dotenv
    load_dotenv('../.env')
    return jsonify({
        'name': os.getenv('USER_NAME', ''),
        'email': os.getenv('USER_EMAIL', ''),
        'phone': os.getenv('USER_PHONE', ''),
        'linkedin': os.getenv('USER_LINKEDIN', ''),
        'resumePath': os.getenv('USER_RESUME_PATH', '')
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)