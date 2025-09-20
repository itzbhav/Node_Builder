#!/usr/bin/env python3
"""
Setup script for Universal Integration Builder
"""

import os
import sys
import subprocess
import platform

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ is required")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
    return True

def check_node_version():
    """Check if Node.js is installed"""
    try:
        result = subprocess.run(['node', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            version = result.stdout.strip()
            print(f"✅ Node.js {version} is installed")
            return True
        else:
            print("❌ Node.js is not installed")
            return False
    except FileNotFoundError:
        print("❌ Node.js is not installed")
        return False

def setup_backend():
    """Setup the backend"""
    print("\n🔧 Setting up backend...")
    
    # Change to backend directory
    os.chdir('backend')
    
    # Install Python dependencies
    if not run_command('pip install -r requirements.txt', 'Installing Python dependencies'):
        return False
    
    # Create .env file if it doesn't exist
    env_file = '.env'
    if not os.path.exists(env_file):
        with open(env_file, 'w') as f:
            f.write('# Environment variables for Universal Integration Builder\n')
            f.write('# Add your OpenAI API key here for enhanced features\n')
            f.write('OPENAI_API_KEY=your_openai_api_key_here\n')
        print("✅ Created .env file")
    
    print("✅ Backend setup completed")
    return True

def setup_frontend():
    """Setup the frontend"""
    print("\n🔧 Setting up frontend...")
    
    # Change to frontend directory
    os.chdir('../frontend')
    
    # Install Node.js dependencies
    if not run_command('npm install', 'Installing Node.js dependencies'):
        return False
    
    print("✅ Frontend setup completed")
    return True

def run_tests():
    """Run basic tests"""
    print("\n🧪 Running basic tests...")
    
    # Change to root directory
    os.chdir('..')
    
    # Run a simple test
    if run_command('python test_final_system.py', 'Running system test'):
        print("✅ All tests passed!")
        return True
    else:
        print("⚠️ Some tests failed, but setup is complete")
        return True

def main():
    """Main setup function"""
    print("🚀 Universal Integration Builder - Setup")
    print("=" * 50)
    
    # Check prerequisites
    print("\n📋 Checking prerequisites...")
    if not check_python_version():
        return False
    
    if not check_node_version():
        print("\n📦 Please install Node.js from https://nodejs.org/")
        return False
    
    # Setup backend
    if not setup_backend():
        return False
    
    # Setup frontend
    if not setup_frontend():
        return False
    
    # Run tests
    if not run_tests():
        return False
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Start the backend: cd backend && python main.py")
    print("2. Start the frontend: cd frontend && npm start")
    print("3. Open http://localhost:3000 in your browser")
    print("4. Test with: https://developers.notion.com/reference")
    
    print("\n📚 Documentation:")
    print("- README.md: Complete setup and usage guide")
    print("- CONTRIBUTING.md: How to contribute")
    print("- Test files: Various test scripts for different components")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 