#!/usr/bin/env python3
"""
Simple test to verify the web API works
"""

import requests
import sys
import time
import subprocess
import signal
import os
from pathlib import Path

def test_health_endpoint():
    """Test the health check endpoint"""
    try:
        response = requests.get('http://localhost:5000/api/health', timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health check passed: {data['message']}")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Cannot connect to server: {e}")
        return False

def test_frontend():
    """Test that frontend loads"""
    try:
        response = requests.get('http://localhost:5000/', timeout=5)
        if response.status_code == 200 and 'PDF Merge Tool' in response.text:
            print("✅ Frontend loads successfully")
            return True
        else:
            print(f"❌ Frontend test failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Cannot load frontend: {e}")
        return False

def main():
    print("🧪 Testing PDF Merge Tool Web Interface")
    print("=" * 50)

    # Start server in background
    print("🚀 Starting test server...")

    # Change to web directory
    os.chdir('web')

    # Start Flask app in background
    server_process = subprocess.Popen([
        'python', 'app.py'
    ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    try:
        # Wait for server to start
        print("⏳ Waiting for server to start...")
        time.sleep(3)

        # Test endpoints
        health_ok = test_health_endpoint()
        frontend_ok = test_frontend()

        if health_ok and frontend_ok:
            print("\n🎉 All tests passed!")
            print("🌐 Open your browser to: http://localhost:5000")
            print("📝 Try uploading some PDFs or images to test the merge functionality")

            # Keep server running for manual testing
            print("\n⌨️  Press Ctrl+C to stop the server and exit...")
            try:
                server_process.wait()
            except KeyboardInterrupt:
                print("\n👋 Stopping server...")
        else:
            print("\n❌ Some tests failed")
            return False

    finally:
        # Clean up server process
        server_process.terminate()
        try:
            server_process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server_process.kill()

    return True

if __name__ == '__main__':
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n👋 Test interrupted by user")
        sys.exit(0)