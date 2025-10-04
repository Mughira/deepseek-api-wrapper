# DeepSeek API Wrapper - Usage Guide

This document provides detailed information on how to use the DeepSeek API wrapper endpoints.

## Base URL
```
http://localhost:5000
```

## Authentication
No authentication required for the wrapper itself. The DeepSeek API key is configured via environment variables.

---

## 📋 Available Endpoints

### 1. Health Check

**Endpoint:** `GET /health`

**Description:** Check if the service is running and healthy.

**Request:**
```bash
curl -X GET http://localhost:5000/health
```

**Response:**
```json
{
  "status": "healthy",
  "service": "deepseek-model-api-wrapper"
}
```

**Status Codes:**
- `200 OK` - Service is healthy

---

### 2. General Processing

**Endpoint:** `POST /process`

**Description:** Process any text prompt through the DeepSeek API with customizable parameters.

**Request Body:**
```json
{
  "prompt": "string (required) - Your question or text to process",
  "model": "string (optional) - Model to use (default: 'deepseek-chat')",
  "max_tokens": "integer (optional) - Maximum tokens in response (default: 300)",
  "temperature": "float (optional) - Creativity level 0.0-2.0 (default: 0.1)"
}
```

**Example Request:**
```bash
curl -X POST http://localhost:5000/process \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Explain quantum computing in simple terms",
    "model": "deepseek-chat",
    "max_tokens": 200,
    "temperature": 0.3
  }'
```

**Minimal Request:**
```bash
curl -X POST http://localhost:5000/process \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "What is the capital of France?"
  }'
```

**Success Response:**
```json
{
  "success": true,
  "data": {
    "id": "chatcmpl-...",
    "object": "chat.completion",
    "created": 1234567890,
    "model": "deepseek-chat",
    "choices": [
      {
        "index": 0,
        "message": {
          "role": "assistant",
          "content": "The capital of France is Paris..."
        },
        "finish_reason": "stop"
      }
    ],
    "usage": {
      "prompt_tokens": 10,
      "completion_tokens": 15,
      "total_tokens": 25
    }
  },
  "message": "The capital of France is Paris..."
}
```

**Error Response:**
```json
{
  "success": false,
  "error": "Error description",
  "data": null
}
```

**Status Codes:**
- `200 OK` - Request processed successfully
- `400 Bad Request` - Invalid request body or missing required fields
- `500 Internal Server Error` - API error or server error

---

### 3. Security Analysis

**Endpoint:** `POST /analyze`

**Description:** Specialized endpoint for security analysis with a security-focused system prompt, particularly useful for Solidity smart contract analysis.

**Request Body:**
```json
{
  "prompt": "string (required) - Code or security question to analyze"
}
```

**Example Request:**
```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "pragma solidity ^0.8.0; contract Example { mapping(address => uint) public balances; function withdraw() public { msg.sender.call{value: balances[msg.sender]}(\"\"); balances[msg.sender] = 0; } }"
  }'
```

**Success Response:**
```json
{
  "success": true,
  "data": {
    "id": "chatcmpl-...",
    "object": "chat.completion",
    "created": 1234567890,
    "model": "deepseek-chat",
    "choices": [
      {
        "index": 0,
        "message": {
          "role": "assistant",
          "content": "This contract has a reentrancy vulnerability..."
        },
        "finish_reason": "stop"
      }
    ],
    "usage": {
      "prompt_tokens": 50,
      "completion_tokens": 100,
      "total_tokens": 150
    }
  },
  "message": "This contract has a reentrancy vulnerability..."
}
```

**Error Response:**
```json
{
  "success": false,
  "error": "Error description"
}
```

**Status Codes:**
- `200 OK` - Analysis completed successfully
- `400 Bad Request` - Invalid request body or missing prompt
- `500 Internal Server Error` - API error or server error

---

## 🔧 Configuration Parameters

### Model Options
- `deepseek-chat` (default) - General purpose chat model
- Other models as supported by DeepSeek API

### Temperature Values
- `0.0` - Most deterministic, focused responses
- `0.1` (default) - Slightly creative but consistent
- `0.5` - Balanced creativity and consistency
- `1.0` - More creative and varied responses
- `2.0` - Maximum creativity (may be less coherent)

### Max Tokens
- Minimum: `1`
- Default: `300`
- Maximum: Depends on model limits (typically 4000-8000)

---

## 📝 Usage Examples

### Basic Question
```bash
curl -X POST http://localhost:5000/process \
  -H "Content-Type: application/json" \
  -d '{"prompt": "What is machine learning?"}'
```

### Code Explanation
```bash
curl -X POST http://localhost:5000/process \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Explain this Python code: def fibonacci(n): return n if n <= 1 else fibonacci(n-1) + fibonacci(n-2)",
    "max_tokens": 500
  }'
```

### Smart Contract Security Analysis
```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "function transfer(address to, uint amount) public { balances[msg.sender] -= amount; balances[to] += amount; }"
  }'
```

### Creative Writing (Higher Temperature)
```bash
curl -X POST http://localhost:5000/process \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Write a short story about a robot learning to paint",
    "temperature": 0.8,
    "max_tokens": 500
  }'
```

---

## ⚠️ Error Handling

### Common Error Responses

**Missing Prompt:**
```json
{
  "success": false,
  "error": "prompt field is required"
}
```

**Invalid JSON:**
```json
{
  "success": false,
  "error": "No JSON data provided"
}
```

**API Rate Limit:**
```json
{
  "success": false,
  "error": "API request failed: 429 Too Many Requests"
}
```

**Invalid API Key:**
```json
{
  "success": false,
  "error": "API request failed: 401 Unauthorized"
}
```

---

## 🚀 Quick Test Script

Save this as `quick_test.sh`:

```bash
#!/bin/bash

echo "Testing DeepSeek API Wrapper..."

# Health check
echo "1. Health Check:"
curl -s http://localhost:5000/health | jq

# Basic processing
echo -e "\n2. Basic Processing:"
curl -s -X POST http://localhost:5000/process \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Hello, how are you?"}' | jq

# Security analysis
echo -e "\n3. Security Analysis:"
curl -s -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Analyze: function unsafe() { selfdestruct(msg.sender); }"}' | jq
```

Run with: `chmod +x quick_test.sh && ./quick_test.sh`

---

## 📊 Response Time and Limits

- **Typical Response Time:** 1-5 seconds
- **Timeout:** 30 seconds
- **Request Size Limit:** No explicit limit (reasonable prompt sizes recommended)
- **Rate Limiting:** Depends on your DeepSeek API plan

---

## 🔒 Security Notes

- API key is configured server-side via environment variables
- No authentication required for wrapper endpoints
- Consider adding authentication for production use
- Monitor API usage to avoid unexpected charges
