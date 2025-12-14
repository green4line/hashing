#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
اسکریپت Demo برای ارائه پروژه
این اسکریپت تمام مراحل demo را به صورت خودکار انجام می‌دهد
"""

import os
import sys
import time
import subprocess
from hash_cracker import HashCracker, generate_hash


def print_header(text):
    """چاپ هدر زیبا"""
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70 + "\n")


def print_step(number, text):
    """چاپ شماره مرحله"""
    print(f"\n{'─'*70}")
    print(f"📍 مرحله {number}: {text}")
    print('─'*70 + "\n")
    time.sleep(1)


def demo_hash_generation():
    """Demo تولید هش"""
    print_header("بخش 1️⃣: تولید هش از پسوردها")
    
    passwords = ['password', 'admin123', 'قدرت', '123456', 'django']
    
    for pwd in passwords:
        md5_hash = generate_hash(pwd, 'md5')
        sha1_hash = generate_hash(pwd, 'sha1')
        
        print(f"🔑 پسورد: {pwd}")
        print(f"   ├─ MD5:    {md5_hash}")
        print(f"   └─ SHA-1:  {sha1_hash}")
        print()
        time.sleep(0.5)


def demo_crack_easy():
    """Demo کرک پسورد ساده"""
    print_header("بخش 2️⃣: کرک پسورد ساده (password)")
    
    # هش MD5 برای "password"
    target = "5f4dcc3b5aa765d61d8327deb882cf99"
    wordlist = "wordlist_sample.txt"
    
    print(f"🎯 هش هدف: {target}")
    print(f"📚 Wordlist: {wordlist}")
    print("\n⏱️  شروع حمله Dictionary Attack...\n")
    
    time.sleep(1)
    
    cracker = HashCracker('md5')
    result = cracker.crack(target, wordlist, verbose=True)
    
    if result:
        password, attempts, elapsed = result
        print("\n" + "🎉"*25)
        print(f"\n✅ موفقیت‌آمیز! پسورد پیدا شد: {password}")
        print("🎉"*25 + "\n")


def demo_crack_medium():
    """Demo کرک پسورد متوسط"""
    print_header("بخش 3️⃣: کرک پسورد پیچیده‌تر (admin123)")
    
    # هش MD5 برای "admin123"
    target = "0192023a7bbd73250516f069df18b500"
    wordlist = "wordlist_sample.txt"
    
    print(f"🎯 هش هدف: {target}")
    print(f"📚 Wordlist: {wordlist}")
    print("\n⏱️  شروع حمله...\n")
    
    time.sleep(1)
    
    cracker = HashCracker('md5')
    result = cracker.crack(target, wordlist, verbose=True)
    
    if result:
        password, attempts, elapsed = result
        print("\n" + "🎉"*25)
        print(f"\n✅ باز هم موفق! پسورد: {password}")
        print("🎉"*25 + "\n")


def demo_crack_farsi():
    """Demo کرک پسورد فارسی"""
    print_header("بخش 4️⃣: کرک پسورد فارسی (قدرت)")
    
    # هش MD5 برای "قدرت"
    target = generate_hash("قدرت", "md5")
    wordlist = "wordlist_sample.txt"
    
    print(f"🎯 هش هدف: {target}")
    print(f"📚 Wordlist: {wordlist}")
    print("\n⏱️  شروع حمله...\n")
    
    time.sleep(1)
    
    cracker = HashCracker('md5')
    result = cracker.crack(target, wordlist, verbose=True)
    
    if result:
        password, attempts, elapsed = result
        print("\n" + "🎉"*25)
        print(f"\n✅ پسورد فارسی هم کرک شد: {password}")
        print("🎉"*25 + "\n")


def demo_comparison():
    """مقایسه الگوریتم‌های مختلف"""
    print_header("بخش 5️⃣: مقایسه سرعت الگوریتم‌ها")
    
    password = "test123"
    wordlist = "wordlist_sample.txt"
    
    algorithms = ['md5', 'sha1', 'sha256']
    results = {}
    
    for algo in algorithms:
        print(f"\n🔄 تست {algo.upper()}...")
        target_hash = generate_hash(password, algo)
        print(f"   هش: {target_hash}")
        
        cracker = HashCracker(algo)
        result = cracker.crack(target_hash, wordlist, verbose=False)
        
        if result:
            pwd, attempts, elapsed = result
            results[algo] = elapsed
            print(f"   ✓ پیدا شد در {elapsed:.4f} ثانیه")
    
    print("\n" + "─"*70)
    print("📊 نتایج:")
    print("─"*70)
    for algo, time_taken in results.items():
        print(f"   {algo.upper():8} → {time_taken:.4f} ثانیه")
    print("─"*70 + "\n")


def demo_failed_crack():
    """Demo کرک ناموفق"""
    print_header("بخش 6️⃣: مثال کرک ناموفق")
    
    # هش برای یک پسورد که در wordlist نیست
    target = "00000000000000000000000000000000"  # هش جعلی
    wordlist = "wordlist_sample.txt"
    
    print(f"🎯 هش هدف: {target}")
    print(f"📚 Wordlist: {wordlist}")
    print("\n⏱️  این هش در wordlist نیست...\n")
    
    time.sleep(1)
    
    cracker = HashCracker('md5')
    result = cracker.crack(target, wordlist, verbose=True)
    
    if not result:
        print("\n" + "❌"*25)
        print("\n⚠️  پسورد پیدا نشد! نیاز به wordlist بهتر.")
        print("❌"*25 + "\n")


def show_statistics():
    """نمایش آمار و نتیجه‌گیری"""
    print_header("📊 آمار و نتیجه‌گیری")
    
    print("""
    نتایج Demo:
    ────────────────────────────────────────────────────
    ✅ تولید هش        : موفق
    ✅ کرک MD5        : موفق  
    ✅ پسورد فارسی     : موفق
    ✅ مقایسه سرعت     : موفق
    ❌ هش نامعتبر      : ناموفق (انتظار می‌رفت)
    ────────────────────────────────────────────────────
    
    📚 درس‌های آموخته شده:
    
    1️⃣  MD5 بسیار ضعیف است و در چند ثانیه کرک می‌شود
    2️⃣  Dictionary Attack روی پسوردهای ساده موثر است
    3️⃣  Wordlist خوب = نرخ موفقیت بالا
    4️⃣  هرگز از MD5/SHA-1 برای پسورد استفاده نکنید!
    5️⃣  همیشه از bcrypt, Argon2, یا PBKDF2 استفاده کنید
    
    ⚠️  توصیه‌های امنیتی:
    
    🔐 استفاده از الگوریتم‌های قوی (bcrypt, Argon2)
    🧂 اضافه کردن Salt به هر پسورد
    🔄 استفاده از Key Derivation Functions
    ⏱️  Slow hashing (مقاومت در برابر brute force)
    🔢 پسوردهای پیچیده و طولانی
    
    ────────────────────────────────────────────────────
    """)


def main():
    """تابع اصلی اجرای demo"""
    print("""
    ╔════════════════════════════════════════════════════════════════╗
    ║                                                                ║
    ║      🔐 Hash Cracker Demo - Dictionary Attack Project 🔐      ║
    ║                                                                ║
    ║          پروژه آموزشی درس طراحی زبان‌های برنامه‌سازی        ║
    ║                    White Hat Hacking 👨‍💻                       ║
    ║                                                                ║
    ╚════════════════════════════════════════════════════════════════╝
    """)
    
    input("\n⏵  برای شروع Demo دکمه Enter را بزنید...\n")
    
    try:
        # مرحله 1: تولید هش
        print_step(1, "تولید هش از پسوردها")
        demo_hash_generation()
        input("\n⏵  Enter برای ادامه...")
        
        # مرحله 2: کرک ساده
        print_step(2, "کرک پسورد ساده")
        demo_crack_easy()
        input("\n⏵  Enter برای ادامه...")
        
        # مرحله 3: کرک متوسط
        print_step(3, "کرک پسورد پیچیده‌تر")
        demo_crack_medium()
        input("\n⏵  Enter برای ادامه...")
        
        # مرحله 4: کرک فارسی
        print_step(4, "کرک پسورد فارسی")
        demo_crack_farsi()
        input("\n⏵  Enter برای ادامه...")
        
        # مرحله 5: مقایسه
        print_step(5, "مقایسه الگوریتم‌ها")
        demo_comparison()
        input("\n⏵  Enter برای ادامه...")
        
        # مرحله 6: ناموفق
        print_step(6, "مثال کرک ناموفق")
        demo_failed_crack()
        input("\n⏵  Enter برای نتیجه‌گیری...")
        
        # نتیجه‌گیری
        show_statistics()
        
        print("\n" + "🎓"*35)
        print("\n   ✅ Demo با موفقیت به پایان رسید!")
        print("   🙏 از توجه شما سپاسگزاریم!")
        print("\n" + "🎓"*35 + "\n")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Demo توسط کاربر متوقف شد.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ خطا: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
