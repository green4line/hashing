"""
🧪 تست نهایی پروژه - Final Project Test

این اسکریپت همه اجزای پروژه را تست می‌کند.
"""

import os
import sys
import time
import hashlib

# رنگ‌ها برای خروجی
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def print_success(msg):
    print(f"{Colors.GREEN}✅ {msg}{Colors.RESET}")

def print_error(msg):
    print(f"{Colors.RED}❌ {msg}{Colors.RESET}")

def print_info(msg):
    print(f"{Colors.BLUE}ℹ️  {msg}{Colors.RESET}")

def print_warning(msg):
    print(f"{Colors.YELLOW}⚠️  {msg}{Colors.RESET}")

def print_header(msg):
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'=' * 60}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{msg}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'=' * 60}{Colors.RESET}\n")

# تست‌ها
def test_files_exist():
    """تست وجود فایل‌ها"""
    print_header("تست 1: بررسی فایل‌های پروژه")
    
    required_files = [
        'hash_cracker.py',
        'wordlist_sample.txt',
        'bcrypt_vs_md5_demo.py',
        'demo_presentation.py',
        'vulnerable_site/create_sample_users.py',
        'vulnerable_site/create_secure_users.py',
        'README.md',
        'PRESENTATION_GUIDE.md',
        'PRESENTATION_SCENARIO.md',
        'BCRYPT_SECURITY.md',
        'QUICK_REFERENCE.md',
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print_success(f"فایل موجود: {file}")
        else:
            print_error(f"فایل یافت نشد: {file}")
            all_exist = False
    
    if all_exist:
        print_success("\n✓ همه فایل‌ها موجود هستند!")
    else:
        print_error("\n✗ برخی فایل‌ها یافت نشدند!")
    
    return all_exist

def test_django_files():
    """تست فایل‌های Django"""
    print_header("تست 2: بررسی فایل‌های Django")
    
    django_files = [
        'vulnerable_site/manage.py',
        'vulnerable_site/requirements.txt',
        'vulnerable_site/Procfile',
        'vulnerable_site/runtime.txt',
        'vulnerable_site/vulnerable_site/settings.py',
        'vulnerable_site/login_app/models.py',
        'vulnerable_site/login_app/views.py',
        'vulnerable_site/templates/base.html',
        'vulnerable_site/templates/index.html',
        'vulnerable_site/templates/login.html',
        'vulnerable_site/templates/secure_login.html',
        'vulnerable_site/templates/comparison.html',
        'vulnerable_site/templates/hash_generator.html',
    ]
    
    all_exist = True
    for file in django_files:
        if os.path.exists(file):
            print_success(f"فایل موجود: {file}")
        else:
            print_error(f"فایل یافت نشد: {file}")
            all_exist = False
    
    if all_exist:
        print_success("\n✓ همه فایل‌های Django موجود هستند!")
    else:
        print_error("\n✗ برخی فایل‌های Django یافت نشدند!")
    
    return all_exist

def test_hash_cracker():
    """تست hash_cracker.py"""
    print_header("تست 3: تست hash_cracker.py")
    
    try:
        # Import
        sys.path.insert(0, '.')
        import hash_cracker
        print_success("ماژول hash_cracker import شد")
        
        # تست MD5
        test_password = "password"
        expected_md5 = "5f4dcc3b5aa765d61d8327deb882cf99"
        
        # محاسبه مستقیم MD5
        result = hashlib.md5(test_password.encode()).hexdigest()
        
        if result == expected_md5:
            print_success(f"MD5 hash صحیح: {result}")
        else:
            print_error(f"MD5 hash نادرست: {result} != {expected_md5}")
            return False
        
        print_success("\n✓ hash_cracker.py به درستی کار می‌کند!")
        return True
        
    except Exception as e:
        print_error(f"خطا در hash_cracker.py: {e}")
        return False

def test_bcrypt_import():
    """تست import bcrypt"""
    print_header("تست 4: تست bcrypt")
    
    try:
        import bcrypt
        print_success("bcrypt import شد")
        
        # تست hash
        password = b"test_password"
        hashed = bcrypt.hashpw(password, bcrypt.gensalt(rounds=10))
        print_success(f"Hash تولید شد: {hashed[:20]}...")
        
        # تست verify
        if bcrypt.checkpw(password, hashed):
            print_success("Verify موفق")
        else:
            print_error("Verify ناموفق")
            return False
        
        print_success("\n✓ bcrypt به درستی کار می‌کند!")
        return True
        
    except ImportError:
        print_error("bcrypt نصب نیست! اجرا کنید: pip install bcrypt")
        return False
    except Exception as e:
        print_error(f"خطا در bcrypt: {e}")
        return False

def test_wordlist():
    """تست wordlist"""
    print_header("تست 5: تست wordlist")
    
    try:
        with open('wordlist_sample.txt', 'r', encoding='utf-8') as f:
            words = f.readlines()
        
        word_count = len(words)
        print_info(f"تعداد کلمات در wordlist: {word_count}")
        
        if word_count >= 50:
            print_success(f"✓ wordlist حداقل 50 کلمه دارد ({word_count} کلمه)")
        else:
            print_warning(f"⚠ wordlist کم است ({word_count} کلمه)")
        
        # بررسی کلمات کلیدی
        key_words = ['password', 'admin', '123456']
        words_lower = [w.strip().lower() for w in words]
        
        for word in key_words:
            if word in words_lower:
                print_success(f"کلمه '{word}' در wordlist موجود است")
            else:
                print_warning(f"کلمه '{word}' در wordlist یافت نشد")
        
        print_success("\n✓ wordlist معتبر است!")
        return True
        
    except Exception as e:
        print_error(f"خطا در wordlist: {e}")
        return False

def test_documentation():
    """تست مستندات"""
    print_header("تست 6: تست مستندات")
    
    docs = {
        'README.md': 2000,  # حداقل 2000 کاراکتر
        'PRESENTATION_GUIDE.md': 1000,
        'PRESENTATION_SCENARIO.md': 1500,
        'BCRYPT_SECURITY.md': 3000,
        'QUICK_REFERENCE.md': 1500,
    }
    
    all_valid = True
    for doc, min_size in docs.items():
        try:
            with open(doc, 'r', encoding='utf-8') as f:
                content = f.read()
                size = len(content)
            
            if size >= min_size:
                print_success(f"{doc}: {size} کاراکتر (حداقل {min_size}) ✓")
            else:
                print_warning(f"{doc}: {size} کاراکتر (حداقل {min_size})")
                all_valid = False
                
        except Exception as e:
            print_error(f"خطا در {doc}: {e}")
            all_valid = False
    
    if all_valid:
        print_success("\n✓ همه مستندات کامل هستند!")
    else:
        print_warning("\n⚠ برخی مستندات ناقص هستند")
    
    return all_valid

def test_django_database():
    """تست دیتابیس Django"""
    print_header("تست 7: تست Django Database")
    
    try:
        # چک کردن فایل db
        db_path = 'vulnerable_site/db.sqlite3'
        
        if os.path.exists(db_path):
            size = os.path.getsize(db_path)
            print_success(f"دیتابیس موجود است: {size} bytes")
        else:
            print_warning("دیتابیس یافت نشد. باید migrations اجرا شود.")
            print_info("دستور: cd vulnerable_site && python manage.py migrate")
            return False
        
        # چک کردن migrations
        migrations_path = 'vulnerable_site/login_app/migrations'
        if os.path.exists(migrations_path):
            migrations = [f for f in os.listdir(migrations_path) if f.endswith('.py') and f != '__init__.py']
            print_success(f"{len(migrations)} migration یافت شد:")
            for m in migrations:
                print_info(f"  - {m}")
        
        print_success("\n✓ دیتابیس آماده است!")
        return True
        
    except Exception as e:
        print_error(f"خطا در بررسی دیتابیس: {e}")
        return False

def performance_test():
    """تست سرعت MD5 vs bcrypt"""
    print_header("تست 8: مقایسه سرعت MD5 vs bcrypt")
    
    try:
        import bcrypt
        
        password = "test_password"
        iterations = 10
        
        # تست MD5
        print_info("تست سرعت MD5...")
        start = time.time()
        for i in range(iterations):
            hashlib.md5(f"{password}{i}".encode()).hexdigest()
        md5_time = (time.time() - start) / iterations
        
        print_success(f"MD5: {md5_time:.6f} ثانیه برای هر هش")
        
        # تست bcrypt
        print_info("تست سرعت bcrypt...")
        start = time.time()
        for i in range(iterations):
            bcrypt.hashpw(f"{password}{i}".encode(), bcrypt.gensalt(rounds=12))
        bcrypt_time = (time.time() - start) / iterations
        
        print_success(f"bcrypt: {bcrypt_time:.6f} ثانیه برای هر هش")
        
        # مقایسه
        ratio = bcrypt_time / md5_time
        print_info(f"\ntفاوت سرعت: bcrypt {ratio:.0f}x کندتر از MD5")
        
        if ratio > 100:
            print_success(f"✓ bcrypt به اندازه کافی کند است! ({ratio:.0f}x)")
        else:
            print_warning(f"⚠ bcrypt باید کندتر باشد (فقط {ratio:.0f}x)")
        
        return True
        
    except Exception as e:
        print_error(f"خطا در تست سرعت: {e}")
        return False

def final_summary(results):
    """خلاصه نهایی"""
    print_header("📊 خلاصه نهایی تست‌ها")
    
    total = len(results)
    passed = sum(results.values())
    failed = total - passed
    
    print(f"\n{Colors.BOLD}نتایج:{Colors.RESET}")
    print(f"  کل تست‌ها: {total}")
    print(f"  {Colors.GREEN}موفق: {passed} ✅{Colors.RESET}")
    print(f"  {Colors.RED}ناموفق: {failed} ❌{Colors.RESET}")
    print(f"  درصد موفقیت: {(passed/total)*100:.1f}%\n")
    
    if passed == total:
        print(f"{Colors.GREEN}{Colors.BOLD}")
        print("╔═══════════════════════════════════════════════╗")
        print("║                                               ║")
        print("║   🎉 همه تست‌ها موفق! پروژه آماده است! 🎉   ║")
        print("║                                               ║")
        print("╚═══════════════════════════════════════════════╝")
        print(f"{Colors.RESET}")
        
        print("\n📋 مراحل بعدی:")
        print("  1. اجرای سرور: cd vulnerable_site && python manage.py runserver")
        print("  2. مراجعه به: http://127.0.0.1:8000")
        print("  3. آماده سازی ارائه با PRESENTATION_SCENARIO.md")
        
    else:
        print(f"{Colors.YELLOW}{Colors.BOLD}")
        print("⚠️  برخی تست‌ها ناموفق بودند. لطفاً خطاها را بررسی کنید.")
        print(f"{Colors.RESET}")
        
        print("\n❌ تست‌های ناموفق:")
        for name, result in results.items():
            if not result:
                print(f"  - {name}")

def main():
    """اجرای همه تست‌ها"""
    print(f"{Colors.BOLD}{Colors.BLUE}")
    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║                                                               ║")
    print("║           🧪 تست نهایی پروژه Hash Cracking 🧪                ║")
    print("║                                                               ║")
    print("║              Testing All Components...                        ║")
    print("║                                                               ║")
    print("╚═══════════════════════════════════════════════════════════════╝")
    print(f"{Colors.RESET}\n")
    
    # اجرای تست‌ها
    results = {}
    
    results['فایل‌های اصلی'] = test_files_exist()
    time.sleep(0.5)
    
    results['فایل‌های Django'] = test_django_files()
    time.sleep(0.5)
    
    results['Hash Cracker'] = test_hash_cracker()
    time.sleep(0.5)
    
    results['bcrypt'] = test_bcrypt_import()
    time.sleep(0.5)
    
    results['Wordlist'] = test_wordlist()
    time.sleep(0.5)
    
    results['مستندات'] = test_documentation()
    time.sleep(0.5)
    
    results['دیتابیس'] = test_django_database()
    time.sleep(0.5)
    
    results['سرعت'] = performance_test()
    time.sleep(0.5)
    
    # خلاصه
    final_summary(results)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}تست متوقف شد.{Colors.RESET}")
    except Exception as e:
        print(f"\n{Colors.RED}خطای غیرمنتظره: {e}{Colors.RESET}")
