#!/usr/bin/env python3
"""
Startup script for Rocket Dispersion Analysis Web Application

This script provides an easy way to start the Flask web application.
It handles dependency checking and provides helpful startup information.

Usage:
    python run_web_app.py

Author: AI Assistant
Date: 2024
"""

import sys
import subprocess
import webbrowser
import time
import os
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed."""
    required_packages = ['flask', 'numpy', 'matplotlib']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n📦 Installing missing packages...")
        
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing_packages)
            print("✅ All packages installed successfully!")
        except subprocess.CalledProcessError:
            print("❌ Failed to install packages. Please run:")
            print(f"   pip install {' '.join(missing_packages)}")
            return False
    
    return True

def create_directories():
    """Create necessary directories if they don't exist."""
    directories = ['templates', 'static']
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)

def main():
    """Main startup function."""
    print("🚀 Rocket Dispersion Analysis Web Application")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required!")
        print(f"   Current version: {sys.version}")
        sys.exit(1)
    
    print(f"✅ Python version: {sys.version.split()[0]}")
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Create directories
    create_directories()
    print("✅ Directory structure ready")
    
    # Check if app.py exists
    if not os.path.exists('app.py'):
        print("❌ app.py not found! Please ensure you're in the correct directory.")
        sys.exit(1)
    
    print("\n🌐 Starting Flask web application...")
    print("📱 The application will be available at: http://localhost:5000")
    print("🔄 Press Ctrl+C to stop the server")
    print("\n" + "=" * 50)
    
    # Start the Flask app
    try:
        # Import and run the Flask app
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n\n👋 Application stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
