#!/usr/bin/env python3
"""
Quick Start Script for Aryan Chauhan's Portfolio
Run this script to start the Flask application
"""

import os
import sys
import subprocess

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    return True

def install_requirements():
    """Install required packages"""
    print("📦 Installing requirements...")
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        print("✅ Requirements installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install requirements")
        print("   Try: pip install -r requirements.txt")
        return False

def check_files():
    """Check if required files exist"""
    required_files = [
        'app.py',
        'templates/index.html',
        'static/css/style.css',
        'static/js/script.js',
        'requirements.txt'
    ]

    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)

    if missing_files:
        print("❌ Missing required files:")
        for file in missing_files:
            print(f"   - {file}")
        return False

    print("✅ All required files found")
    return True

def create_missing_files():
    """Create placeholder files if they don't exist"""
    # Create messages.csv if it doesn't exist
    if not os.path.exists('messages.csv'):
        with open('messages.csv', 'w', newline='', encoding='utf-8') as f:
            f.write('timestamp,name,email,message\n')
        print("📄 Created messages.csv")

    # Create resume.pdf placeholder if it doesn't exist
    if not os.path.exists('resume.pdf'):
        with open('resume.pdf', 'w', encoding='utf-8') as f:
            f.write('This is a placeholder for Aryan Chauhan\'s resume.\nPlease replace this file with the actual resume PDF.\n')
        print("📄 Created resume.pdf placeholder")

    # Create profile image placeholder if it doesn't exist
    os.makedirs('static/images', exist_ok=True)
    if not os.path.exists('static/images/1.png'):
        with open('static/images/1.png', 'w', encoding='utf-8') as f:
            f.write('# This is a placeholder for Aryan Chauhan\'s profile image\n# Please replace this file with the actual profile image\n')
        print("🖼️  Created profile image placeholder")

def run_flask_app():
    """Run the Flask application"""
    print("🚀 Starting Flask application...")
    print("📍 Access at: http://localhost:5000")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 50)

    try:
        os.system(f'{sys.executable} app.py')
    except KeyboardInterrupt:
        print("\n👋 Server stopped")
    except Exception as e:
        print(f"❌ Error starting server: {e}")

def main():
    """Main function"""
    print("🎨 Aryan Chauhan - Premium Portfolio Setup")
    print("=" * 50)

    # Check Python version
    if not check_python_version():
        return

    # Check files
    if not check_files():
        return

    # Create missing files
    create_missing_files()

    # Install requirements
    if not install_requirements():
        return

    # Run the application
    run_flask_app()

if __name__ == '__main__':
    main()
