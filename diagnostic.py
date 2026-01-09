"""
Complete System Diagnostic - Run this to check everything
"""

import os
import sys
from pathlib import Path

def check_mark(condition, message):
    """Print colored check mark or X"""
    if condition:
        print(f"   ✓ {message}")
        return True
    else:
        print(f"   ✗ {message}")
        return False

def main():
    print("=" * 60)
    print("NMIMS Chatbot - System Diagnostic")
    print("=" * 60)
    print()
    
    issues = []
    
    # 1. Check .env file
    print("1. Configuration Files")
    env_exists = Path(".env").exists()
    check_mark(env_exists, ".env file exists")
    if not env_exists:
        issues.append("Create .env file (copy from .env.example)")
    
    env_example_exists = Path(".env.example").exists()
    check_mark(env_example_exists, ".env.example exists")
    print()
    
    # 2. Check .env contents
    if env_exists:
        print("2. Environment Variables")
        try:
            from dotenv import load_dotenv
            load_dotenv()
            
            required_vars = [
                "AWS_ACCESS_KEY_ID",
                "AWS_SECRET_ACCESS_KEY",
                "BUCKET_NAME",
                "FLASK_SECRET_KEY",
                "ADMIN_HASHED_PASSWORD"
            ]
            
            for var in required_vars:
                value = os.getenv(var)
                exists = value is not None and value != "" and "your_" not in value.lower()
                check_mark(exists, f"{var} is configured")
                if not exists:
                    issues.append(f"Set {var} in .env file")
                    
        except ImportError:
            print("   ⚠ python-dotenv not installed (run: pip install python-dotenv)")
            issues.append("Install python-dotenv")
        print()
    else:
        print("2. Environment Variables")
        print("   ⚠ Skipped (no .env file)")
        print()
    
    # 3. Check Python packages
    print("3. Python Dependencies")
    required_packages = [
        "flask",
        "boto3",
        "langchain",
        "langchain_aws",
        "faiss_cpu",
        "flask_bcrypt",
        "python_dotenv",
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace("_", "-").replace("-", "_"))
            check_mark(True, f"{package} installed")
        except ImportError:
            check_mark(False, f"{package} installed")
            missing_packages.append(package)
    
    if missing_packages:
        issues.append(f"Install packages: pip install {' '.join(missing_packages)}")
    print()
    
    # 4. Check directory structure
    print("4. Directory Structure")
    required_dirs = [
        ("Admin", "Admin service directory"),
        ("User", "User service directory"),
        ("Admin/templates", "Admin templates"),
        ("User/templates", "User templates"),
    ]
    
    for dir_path, description in required_dirs:
        exists = Path(dir_path).exists()
        check_mark(exists, description)
        if not exists:
            issues.append(f"Missing directory: {dir_path}")
    print()
    
    # 5. Check key files
    print("5. Key Files")
    required_files = [
        ("Admin/app.py", "Admin Flask app"),
        ("Admin/backend_processor.py", "Backend processor"),
        ("User/app.py", "User Flask app"),
        ("User/rag_backend.py", "RAG backend"),
        ("docker-compose.yml", "Docker compose file"),
    ]
    
    for file_path, description in required_files:
        exists = Path(file_path).exists()
        check_mark(exists, description)
        if not exists:
            issues.append(f"Missing file: {file_path}")
    print()
    
    # 6. Check AWS connection (if configured)
    if env_exists and os.getenv("AWS_ACCESS_KEY_ID"):
        print("6. AWS Connection")
        try:
            import boto3
            
            # Try S3
            try:
                s3 = boto3.client('s3',
                    aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
                    aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
                    region_name=os.getenv('AWS_DEFAULT_REGION', 'ap-south-1')
                )
                s3.list_buckets()
                check_mark(True, "S3 connection successful")
            except Exception as e:
                check_mark(False, f"S3 connection failed: {str(e)[:50]}")
                issues.append("Check AWS credentials and permissions")
            
            # Check bucket
            bucket_name = os.getenv('BUCKET_NAME')
            if bucket_name:
                try:
                    s3.head_bucket(Bucket=bucket_name)
                    check_mark(True, f"Bucket '{bucket_name}' exists")
                except:
                    check_mark(False, f"Bucket '{bucket_name}' not found")
                    issues.append(f"Create S3 bucket: {bucket_name}")
            
        except ImportError:
            print("   ⚠ boto3 not installed")
            issues.append("Install boto3")
        print()
    else:
        print("6. AWS Connection")
        print("   ⚠ Skipped (AWS not configured)")
        print()
    
    # 7. Check if services are running
    print("7. Running Services")
    try:
        import socket
        
        # Check port 5000 (Admin)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('localhost', 5000))
        sock.close()
        admin_running = result == 0
        check_mark(admin_running, "Admin service (port 5000)")
        
        # Check port 8086 (User)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('localhost', 8086))
        sock.close()
        user_running = result == 0
        check_mark(user_running, "User service (port 8086)")
        
        if not (admin_running and user_running):
            issues.append("Start services with: .\\start.ps1 or docker-compose up")
            
    except Exception as e:
        print(f"   ⚠ Could not check services: {e}")
    print()
    
    # Summary
    print("=" * 60)
    if issues:
        print(f"⚠ Found {len(issues)} issue(s):")
        print()
        for i, issue in enumerate(issues, 1):
            print(f"{i}. {issue}")
        print()
        print("Follow these steps to fix the issues.")
    else:
        print("✓ All checks passed!")
        print()
        print("Your system is ready. If still having issues:")
        print("  1. Check Admin logs at http://localhost:5000")
        print("  2. Upload documents via Admin panel")
        print("  3. Test chatbot at http://localhost:8086")
    print("=" * 60)

if __name__ == "__main__":
    main()
