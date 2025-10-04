import os
import requests
from flask import Flask, request, jsonify
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

class DeepSeekAPI:
    def __init__(self, api_url=None, api_key=None):
        self.api_url = api_url or os.getenv('DEEPSEEK_API_URL') or "https://api.deepseek.com/chat/completions"
        self.api_key = api_key or os.getenv('DEEPSEEK_API_KEY') or "sk-36b715ed286e45a1bf0df13f01bb33c0"
        
        if not self.api_key:
            raise ValueError("DeepSeek API key is required")
    
    def process_request(self, prompt, model='deepseek-chat', max_tokens=300, temperature=0.1):
        """Process a request through the DeepSeek API"""
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }
        
        payload = {
            'model': model,
            'messages': [
                {
                    'role': 'system',
                    'content': 'You are a helpful AI assistant. Provide detailed and accurate responses.'
                },
                {
                    'role': 'user',
                    'content': prompt
                }
            ],
            'max_tokens': max_tokens,
            'temperature': temperature,
            'stream': False
        }
        
        try:
            logger.info(f"Making request to DeepSeek API: {self.api_url}")
            response = requests.post(self.api_url, json=payload, headers=headers, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            return {
                'success': True,
                'data': result,
                'message': result.get('choices', [{}])[0].get('message', {}).get('content', '')
            }
            
        except requests.exceptions.RequestException as e:
            logger.error(f"API request failed: {str(e)}")
            return {
                'success': False,
                'error': f"API request failed: {str(e)}",
                'data': None
            }
        except Exception as e:
            logger.error(f"Unexpected error: {str(e)}")
            return {
                'success': False,
                'error': f"Unexpected error: {str(e)}",
                'data': None
            }

# Initialize DeepSeek API client
deepseek_client = DeepSeekAPI()

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'deepseek-model-api-wrapper'})

@app.route('/process', methods=['POST'])
def process_request():
    """Main endpoint to process requests through DeepSeek API"""
    try:
        # Get request data
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'error': 'No JSON data provided'
            }), 400
        
        # Extract required fields
        prompt = data.get('prompt')
        if not prompt:
            return jsonify({
                'success': False,
                'error': 'prompt field is required'
            }), 400
        
        # Extract optional parameters
        model = data.get('model', 'deepseek-chat')
        max_tokens = data.get('max_tokens', 300)
        temperature = data.get('temperature', 0.1)
        
        # Validate parameters
        if not isinstance(max_tokens, int) or max_tokens <= 0:
            max_tokens = 300
        
        if not isinstance(temperature, (int, float)) or temperature < 0 or temperature > 2:
            temperature = 0.1
        
        logger.info(f"Processing request with prompt length: {len(prompt)}")
        
        # Process through DeepSeek API
        result = deepseek_client.process_request(
            prompt=prompt,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature
        )
        
        if result['success']:
            return jsonify(result), 200
        else:
            return jsonify(result), 500
            
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        return jsonify({
            'success': False,
            'error': f"Internal server error: {str(e)}"
        }), 500

@app.route('/analyze', methods=['POST'])
def analyze_security():
    """Specialized endpoint for security analysis (like the original code)"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'error': 'No JSON data provided'
            }), 400
        
        prompt = data.get('prompt')
        if not prompt:
            return jsonify({
                'success': False,
                'error': 'prompt field is required'
            }), 400
        
        # Use security-focused system message
        headers = {
            'Authorization': f'Bearer {deepseek_client.api_key}',
            'Content-Type': 'application/json'
        }
        
        payload = {
            'model': 'deepseek-chat',
            'messages': [
                {
                    'role': 'system',
                    'content': 'You are a security expert specializing in Solidity smart contract vulnerability analysis. Provide detailed, accurate analysis following the specified format.'
                },
                {
                    'role': 'user',
                    'content': prompt
                }
            ],
            'max_tokens': 300,
            'temperature': 0.1,
            'stream': False
        }
        
        try:
            response = requests.post(deepseek_client.api_url, json=payload, headers=headers, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            return jsonify({
                'success': True,
                'data': result,
                'message': result.get('choices', [{}])[0].get('message', {}).get('content', '')
            }), 200
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Security analysis API request failed: {str(e)}")
            return jsonify({
                'success': False,
                'error': f"API request failed: {str(e)}"
            }), 500
            
    except Exception as e:
        logger.error(f"Error in security analysis: {str(e)}")
        return jsonify({
            'success': False,
            'error': f"Internal server error: {str(e)}"
        }), 500

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'False').lower() == 'true'
    
    logger.info(f"Starting DeepSeek API Wrapper on port {port}")
    app.run(host='0.0.0.0', port=port, debug=debug)
