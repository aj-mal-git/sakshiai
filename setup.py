#!/usr/bin/env python3
"""
Sakshi.AI Setup and Initialization Script
Helps setup the environment and run initial checks
"""

import os
import sys
import subprocess
import sqlite3
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version}")
    return True

def create_directories():
    """Create necessary directories"""
    directories = [
        'videos',
        'data',
        'config',
        'static',
        'static/css',
        'static/js',
        'static/images'
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")

def install_requirements():
    """Install Python requirements"""
    try:
        print("📦 Installing Python requirements...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        print("✅ Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False

def initialize_database():
    """Initialize SQLite database"""
    try:
        from app import app, db
        
        with app.app_context():
            # Create all database tables
            db.create_all()
            print("✅ Database initialized successfully")
            
            # Check if tables were created
            db_path = 'data/sakshi.db'
            if os.path.exists(db_path):
                conn = sqlite3.connect(db_path)
                cursor = conn.cursor()
                cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
                tables = cursor.fetchall()
                print(f"✅ Database tables created: {len(tables)} tables")
                for table in tables:
                    print(f"   - {table[0]}")
                conn.close()
            
        return True
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        return False

def check_video_files():
    """Check for video files in videos directory"""
    videos_dir = Path('videos')
    video_files = list(videos_dir.glob('*.mp4')) + list(videos_dir.glob('*.avi')) + list(videos_dir.glob('*.mov'))
    
    if not video_files:
        print("⚠️  No video files found in videos/ directory")
        print("   Please add your .mp4, .avi, or .mov files to the videos/ directory")
        print("   Example: cp /path/to/your/video.mp4 videos/")
    else:
        print(f"✅ Found {len(video_files)} video file(s):")
        for video in video_files:
            print(f"   - {video.name}")

def test_imports():
    """Test if all required packages can be imported"""
    required_packages = [
        ('cv2', 'OpenCV'),
        ('flask', 'Flask'),
        ('ultralytics', 'Ultralytics YOLO'),
        ('torch', 'PyTorch'),
        ('numpy', 'NumPy'),
        ('PIL', 'Pillow'),
        ('socketio', 'Socket.IO')
    ]
    
    failed_imports = []
    
    for package, name in required_packages:
        try:
            __import__(package)
            print(f"✅ {name} imported successfully")
        except ImportError as e:
            print(f"❌ Failed to import {name}: {e}")
            failed_imports.append(name)
    
    return len(failed_imports) == 0

def download_yolo_model():
    """Download YOLO model if not present"""
    try:
        from ultralytics import YOLO
        print("📥 Downloading YOLOv8 model...")
        model = YOLO('yolov8n.pt')  # This will download if not present
        print("✅ YOLOv8 model ready")
        return True
    except Exception as e:
        print(f"❌ Failed to download YOLO model: {e}")
        return False

def create_sample_config():
    """Create sample configuration files"""
    config_dir = Path('config')
    
    # Sample app configuration
    app_config = {
        "debug": True,
        "host": "0.0.0.0",
        "port": 5000,
        "secret_key": "sakshi-ai-secret-key-2025",
        "database_url": "sqlite:///data/sakshi.db"
    }
    
    import json
    with open(config_dir / 'app_config.json', 'w') as f:
        json.dump(app_config, f, indent=2)
    
    print("✅ Sample configuration created in config/app_config.json")

def print_startup_instructions():
    """Print instructions for starting the application"""
    print("\n" + "="*60)
    print("🚀 SAKSHI.AI SETUP COMPLETE!")
    print("="*60)
    print("\n📋 To start the application:")
    print("   python app.py")
    print("\n🌐 Then open your browser and go to:")
    print("   http://localhost:5000")
    print("\n📝 Next steps:")
    print("   1. Add video files to the videos/ directory")
    print("   2. Open the dashboard")
    print("   3. Start monitoring by selecting a video file")
    print("   4. Configure counting lines or ROI areas as needed")
    print("\n💡 For help and documentation:")
    print("   - Read README.md")
    print("   - Check the troubleshooting section")
    print("   - Visit: https://github.com/yourusername/sakshiai")
    print("\n" + "="*60)

def main():
    """Main setup function"""
    print("🎯 Sakshi.AI - Intelligent Video Analytics Platform")
    print("🏢 Powered by ThinkNeural.AI")
    print("="*60)
    print("Starting setup process...\n")
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Install requirements
    if not install_requirements():
        print("❌ Setup failed during requirements installation")
        sys.exit(1)
    
    # Test imports
    if not test_imports():
        print("❌ Some required packages failed to import")
        print("Try running: pip install -r requirements.txt")
        sys.exit(1)
    
    # Download YOLO model
    download_yolo_model()
    
    # Initialize database
    if not initialize_database():
        print("❌ Database initialization failed")
        sys.exit(1)
    
    # Check for video files
    check_video_files()
    
    # Create sample config
    create_sample_config()
    
    # Print startup instructions
    print_startup_instructions()

if __name__ == "__main__":
    main()