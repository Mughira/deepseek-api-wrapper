# DeepSeek API Wrapper

A Docker-based Python Flask application that provides HTTP endpoints for interacting with the DeepSeek API.

## Features

- **REST API endpoints** for processing requests through DeepSeek API
- **Docker containerization** for easy deployment
- **Health check endpoint** for monitoring
- **Specialized security analysis endpoint** for Solidity smart contract analysis
- **Error handling and logging**
- **Environment variable configuration**

## API Endpoints

### 1. Health Check
```
GET /health
```
Returns the health status of the service.

### 2. General Processing
```
POST /process
```
Process any prompt through the DeepSeek API.

**Request Body:**
```json
{
  "prompt": "Your question or text to analyze",
  "model": "deepseek-chat",
  "max_tokens": 300,
  "temperature": 0.1
}
```

**Response:**
```json
{
  "success": true,
  "data": { ... },
  "message": "AI response content"
}
```

### 3. Security Analysis
```
POST /analyze
```
Specialized endpoint for security analysis with a security-focused system prompt.

**Request Body:**
```json
{
  "prompt": "Solidity code or security question"
}
```

## Quick Start

### Using Docker Compose (Recommended)

1. Clone or create the project directory
2. Copy `.env.example` to `.env` and update with your API key:
   ```bash
   cp .env.example .env
   ```
3. Edit `.env` and set your DeepSeek API key:
   ```
   DEEPSEEK_API_KEY=your-actual-api-key-here
   ```
4. Start the application:
   ```bash
   docker-compose up -d
   ```

The API will be available at `http://localhost:5000`

### Using Docker directly

1. Build the image:
   ```bash
   docker build -t deepseek-api-wrapper .
   ```

2. Run the container:
   ```bash
   docker run -d \
     -p 5000:5000 \
     -e DEEPSEEK_API_KEY=your-api-key-here \
     --name deepseek-api-wrapper \
     deepseek-api-wrapper
   ```

### Local Development

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set environment variables:
   ```bash
   export DEEPSEEK_API_KEY=your-api-key-here
   ```

3. Run the application:
   ```bash
   python app.py
   ```

## Environment Variables

- `DEEPSEEK_API_URL`: DeepSeek API endpoint (default: https://api.deepseek.com/chat/completions)
- `DEEPSEEK_API_KEY`: Your DeepSeek API key (required)
- `DEBUG`: Enable debug mode (default: false)
- `PORT`: Port to run the application on (default: 5000)

## Example Usage

### Test the health endpoint:
```bash
curl http://localhost:5000/health
```

### Process a general request:
```bash
curl -X POST http://localhost:5000/process \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Explain quantum computing in simple terms",
    "max_tokens": 200,
    "temperature": 0.3
  }'
```

### Security analysis:
```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "pragma solidity ^0.8.0; contract Example { mapping(address => uint) public balances; function withdraw() public { msg.sender.call{value: balances[msg.sender]}(\"\"); balances[msg.sender] = 0; } }"
  }'
```

## Security Notes

- The application runs as a non-root user inside the container
- API keys should be provided via environment variables
- The default API key in the code is for demonstration only - replace it with your actual key
- Consider using Docker secrets or other secure methods for production deployments

## Monitoring

The application includes:
- Health check endpoint at `/health`
- Docker health checks configured
- Structured logging for debugging and monitoring
