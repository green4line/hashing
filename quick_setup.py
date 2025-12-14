#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
اسکریپت راه‌اندازی سریع پروژه
"""

import os
import sys
import subprocess


def print_colored(text, color="green"):
    """چاپ رنگی"""
    colors = {
        "green": "\033[92m",
        "red": "\033[91m",
        "yellow": "\033[93m",
        "blue": "\033[94m",
        "end": "\033[0m"
    }
    print(f"{colors.get(color, '')}{text}{colors['end']}")


def run_command(cmd, description):
    """اجرای دستور"""
    print_colored(f"\n→ {description}...", "blue")
    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=True, text=True)
        print_colored(f"✓ {description} انجام شد", "green")
        return True
    except subprocess.CalledProcessError as e:
        print_colored(f"✗ خطا: {e}", "red")
        return False


def setup_django():
    """راه‌اندازی Django"""
    print_colored("\n" + "="*60, "blue")
    print_colored("راه‌اندازی پروژه Django", "blue")
    print_colored("="*60, "blue")
    
    os.chdir("vulnerable_site")
    
    # نصب وابستگی‌ها
    if not run_command("pip install -r requirements.txt", "نصب وابستگی‌ها"):
        return False
    
    # Migration
    if not run_command("python manage.py makemigrations", "ایجاد migrations"):
        return False
    
    if not run_command("python manage.py migrate", "اعمال migrations"):
        return False
    
    # ایجاد کاربران نمونه
    print_colored("\n→ ایجاد کاربران نمونه...", "blue")
    create_users = """
from login_app.models import VulnerableUser
VulnerableUser.objects.all().delete()
VulnerableUser.objects.create(username='admin', password_hash='plain:admin123')
VulnerableUser.objects.create(username='test', password_hash='plain:password')
VulnerableUser.objects.create(username='user1', password_hash='plain:123456')
print('کاربران ایجاد شدند!')
"""
    
    with open("temp_setup.py", "w", encoding="utf-8") as f:
        f.write(create_users)
    
    run_command("python manage.py shell < temp_setup.py", "ایجاد کاربران")
    
    if os.path.exists("temp_setup.py"):
        os.remove("temp_setup.py")
    
    print_colored("\n✓ Django آماده است!", "green")
    print_colored("\n→ اجرای سرور Django...", "blue")
    print_colored("   سایت روی http://127.0.0.1:8000 در دسترس خواهد بود", "yellow")
    print_colored("   برای توقف: Ctrl+C", "yellow")
    
    os.system("python manage.py runserver")


def test_hash_cracker():
    """تست سریع hash cracker"""
    print_colored("\n" + "="*60, "blue")
    print_colored("تست Hash Cracker", "blue")
    print_colored("="*60, "blue")
    
    print_colored("\n→ تولید هش نمونه...", "blue")
    os.system("python hash_cracker.py --generate password md5")
    
    print_colored("\n→ کراک یک هش ساده...", "blue")
    os.system("python hash_cracker.py 5f4dcc3b5aa765d61d8327deb882cf99 wordlist_sample.txt md5")


def show_menu():
    """نمایش منو"""
    print("""
    ╔══════════════════════════════════════════════════════╗
    ║     🔐 Hash Cracker Project - راه‌انداز سریع 🔐     ║
    ╚══════════════════════════════════════════════════════╝
    
    انتخاب کنید:
    
    1️⃣  راه‌اندازی و اجرای Django
    2️⃣  تست Hash Cracker
    3️⃣  اجرای Demo کامل
    4️⃣  نمایش راهنما
    5️⃣  خروج
    """)


def show_help():
    """نمایش راهنما"""
    print("""
    📚 راهنمای سریع:
    ═══════════════════════════════════════════════════
    
    🔧 دستورات اصلی:
    
    • تولید هش:
      python hash_cracker.py --generate [PASSWORD] [md5|sha1|sha256]
    
    • کراک هش:
      python hash_cracker.py [HASH] wordlist_sample.txt [md5|sha1|sha256]
    
    • اجرای Django:
      cd vulnerable_site
      python manage.py runserver
    
    • اجرای Demo:
      python demo_presentation.py
    
    ═══════════════════════════════════════════════════
    
    📖 برای اطلاعات بیشتر README.md را مطالعه کنید.
    """)


def main():
    """تابع اصلی"""
    current_dir = os.getcwd()
    
    while True:
        show_menu()
        choice = input("انتخاب شما: ").strip()
        
        if choice == "1":
            setup_django()
            os.chdir(current_dir)
        
        elif choice == "2":
            test_hash_cracker()
        
        elif choice == "3":
            print_colored("\n→ اجرای Demo...", "blue")
            os.system("python demo_presentation.py")
        
        elif choice == "4":
            show_help()
        
        elif choice == "5":
            print_colored("\n👋 خداحافظ!", "green")
            break
        
        else:
            print_colored("\n✗ انتخاب نامعتبر!", "red")
        
        input("\n⏵  Enter برای بازگشت به منو...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print_colored("\n\n⚠️  برنامه متوقف شد.", "yellow")
        sys.exit(0)
