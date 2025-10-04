#!/usr/bin/env python3
"""
Test script for the DeepSeek API Wrapper
"""

import requests
import json
import time

BASE_URL = "http://localhost:5000"

def test_health():
    """Test the health endpoint"""
    print("Testing health endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Health check failed: {e}")
        return False

def test_process():
    """Test the general process endpoint"""
    print("\nTesting process endpoint...")
    payload = {
        "prompt": "What is the capital of France?",
        "max_tokens": 100,
        "temperature": 0.1
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/process",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status: {response.status_code}")
        result = response.json()
        print(f"Success: {result.get('success')}")
        if result.get('success'):
            print(f"Message: {result.get('message', '')[:200]}...")
        else:
            print(f"Error: {result.get('error')}")
        return response.status_code == 200
    except Exception as e:
        print(f"Process test failed: {e}")
        return False

def test_analyze():
    """Test the security analysis endpoint"""
    print("\nTesting analyze endpoint...")
    payload = {
        "prompt": "Analyze this simple Solidity function for security issues: function transfer(address to, uint amount) public { balances[msg.sender] -= amount; balances[to] += amount; }"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/analyze",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status: {response.status_code}")
        result = response.json()
        print(f"Success: {result.get('success')}")
        if result.get('success'):
            print(f"Analysis: {result.get('message', '')[:200]}...")
        else:
            print(f"Error: {result.get('error')}")
        return response.status_code == 200
    except Exception as e:
        print(f"Analyze test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("DeepSeek API Wrapper Test Suite")
    print("=" * 40)
    
    # Wait a moment for the service to be ready
    print("Waiting for service to be ready...")
    time.sleep(2)
    
    tests = [
        ("Health Check", test_health),
        ("Process Endpoint", test_process),
        ("Analyze Endpoint", test_analyze)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n{test_name}")
        print("-" * len(test_name))
        success = test_func()
        results.append((test_name, success))
    
    print("\n" + "=" * 40)
    print("Test Results:")
    for test_name, success in results:
        status = "PASS" if success else "FAIL"
        print(f"{test_name}: {status}")
    
    all_passed = all(success for _, success in results)
    print(f"\nOverall: {'ALL TESTS PASSED' if all_passed else 'SOME TESTS FAILED'}")

if __name__ == "__main__":
    main()
