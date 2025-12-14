#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
نمایش تفاوت سرعت کراک MD5 vs bcrypt
این اسکریپت به صورت عملی نشان می‌دهد چرا bcrypt امن است
"""

import hashlib
import bcrypt
import time


def crack_md5_demo():
    """
    کراک MD5 - بسیار سریع!
    """
    print("\n" + "="*70)
    print("  🔓 تست کراک MD5 (آسیب‌پذیر)")
    print("="*70 + "\n")
    
    target_password = "password"
    target_hash = hashlib.md5(target_password.encode()).hexdigest()
    
    print(f"🎯 هش هدف (MD5): {target_hash}")
    print(f"📝 پسورد واقعی: {target_password}")
    print("\n⏱️  شروع تلاش‌ها...\n")
    
    wordlist = ['admin', '123456', 'qwerty', 'password', 'test']
    
    start_time = time.time()
    attempts = 0
    
    for word in wordlist:
        attempts += 1
        hash_attempt = hashlib.md5(word.encode()).hexdigest()
        
        if hash_attempt == target_hash:
            elapsed = time.time() - start_time
            print(f"✅ پیدا شد! پسورد: '{word}'")
            print(f"📊 تعداد تلاش: {attempts}")
            print(f"⏱️  زمان: {elapsed:.6f} ثانیه")
            print(f"⚡ سرعت: {attempts/elapsed:,.0f} hash/s")
            break
    
    print("\n💀 نتیجه: MD5 در کسری از ثانیه کراک شد!")


def crack_bcrypt_demo():
    """
    تلاش برای کراک bcrypt - بسیار کند!
    """
    print("\n" + "="*70)
    print("  🛡️  تست کراک bcrypt (امن)")
    print("="*70 + "\n")
    
    target_password = "password"
    # ایجاد هش bcrypt
    salt = bcrypt.gensalt(rounds=12)
    target_hash = bcrypt.hashpw(target_password.encode(), salt)
    
    print(f"🎯 هش هدف (bcrypt): {target_hash.decode()}")
    print(f"📝 پسورد واقعی: {target_password}")
    print("\n⏱️  شروع تلاش‌ها (این کند است)...\n")
    
    wordlist = ['admin', '123456', 'qwerty', 'password', 'test']
    
    start_time = time.time()
    attempts = 0
    
    for word in wordlist:
        attempts += 1
        attempt_start = time.time()
        
        # بررسی پسورد با bcrypt
        match = bcrypt.checkpw(word.encode(), target_hash)
        attempt_time = time.time() - attempt_start
        
        print(f"  تلاش {attempts}: '{word}' ... {attempt_time:.3f}s", end="")
        
        if match:
            elapsed = time.time() - start_time
            print(f" ✓ پیدا شد!")
            print(f"\n✅ پسورد کراک شد: '{word}'")
            print(f"📊 تعداد تلاش: {attempts}")
            print(f"⏱️  زمان کل: {elapsed:.3f} ثانیه")
            print(f"🐌 سرعت: {attempts/elapsed:.1f} hash/s")
            break
        else:
            print(f" ✗")
    
    print("\n🛡️  نتیجه: bcrypt حتی برای چند کلمه هم زمان قابل توجهی برد!")


def comparison_table():
    """
    جدول مقایسه
    """
    print("\n" + "="*70)
    print("  📊 مقایسه MD5 vs bcrypt")
    print("="*70 + "\n")
    
    # محاسبه سرعت واقعی
    print("⏱️  اندازه‌گیری سرعت واقعی...\n")
    
    # MD5
    md5_times = []
    for _ in range(100):
        start = time.time()
        hashlib.md5(b"test_password").hexdigest()
        md5_times.append(time.time() - start)
    md5_avg = sum(md5_times) / len(md5_times)
    
    # bcrypt
    bcrypt_times = []
    salt = bcrypt.gensalt(rounds=12)
    for _ in range(5):  # فقط 5 بار چون خیلی کند است
        start = time.time()
        bcrypt.hashpw(b"test_password", salt)
        bcrypt_times.append(time.time() - start)
    bcrypt_avg = sum(bcrypt_times) / len(bcrypt_times)
    
    print(f"┌{'─'*68}┐")
    print(f"│ {'الگوریتم':<20} │ {'زمان هر هش':^20} │ {'تفاوت':^20} │")
    print(f"├{'─'*68}┤")
    print(f"│ {'MD5 (ناامن)':<20} │ {f'{md5_avg*1000:.4f} ms':^20} │ {'1x':^20} │")
    print(f"│ {'bcrypt (امن)':<20} │ {f'{bcrypt_avg*1000:.2f} ms':^20} │ {f'{bcrypt_avg/md5_avg:.0f}x کندتر':^20} │")
    print(f"└{'─'*68}┘")
    
    print(f"\n💡 bcrypt تقریباً {bcrypt_avg/md5_avg:,.0f} برابر کندتر از MD5 است!")
    print(f"   این یعنی امنیت {bcrypt_avg/md5_avg:,.0f} برابر بیشتر!\n")


def calculate_crack_time():
    """
    محاسبه زمان کراک با wordlist بزرگ
    """
    print("\n" + "="*70)
    print("  ⏳ محاسبه زمان کراک با wordlist واقعی")
    print("="*70 + "\n")
    
    wordlist_size = 100_000_000  # 100 میلیون پسورد (مثل rockyou)
    
    # MD5
    md5_time_per_hash = 0.00001  # ~10 میکروثانیه
    md5_total_seconds = wordlist_size * md5_time_per_hash
    
    print(f"📚 اندازه wordlist: {wordlist_size:,} پسورد\n")
    
    print("❌ MD5:")
    print(f"   • زمان هر هش: {md5_time_per_hash*1000:.5f} ms")
    print(f"   • زمان کل: {md5_total_seconds:.1f} ثانیه = {md5_total_seconds/60:.1f} دقیقه")
    print(f"   • نتیجه: {md5_total_seconds/60:.1f} دقیقه یا حدود {md5_total_seconds/3600:.2f} ساعت\n")
    
    # bcrypt
    bcrypt_time_per_hash = 0.3  # ~300 میلی‌ثانیه
    bcrypt_total_seconds = wordlist_size * bcrypt_time_per_hash
    bcrypt_hours = bcrypt_total_seconds / 3600
    bcrypt_days = bcrypt_hours / 24
    bcrypt_years = bcrypt_days / 365
    
    print("✅ bcrypt:")
    print(f"   • زمان هر هش: {bcrypt_time_per_hash*1000:.1f} ms")
    print(f"   • زمان کل: {bcrypt_total_seconds:,.0f} ثانیه")
    print(f"   • = {bcrypt_hours:,.0f} ساعت")
    print(f"   • = {bcrypt_days:,.0f} روز")
    print(f"   • = {bcrypt_years:.1f} سال!")
    
    print(f"\n🎯 نتیجه:")
    print(f"   • MD5 کراک می‌شود در: چند دقیقه")
    print(f"   • bcrypt کراک می‌شود در: {bcrypt_years:.1f} سال")
    print(f"   • تفاوت: bcrypt {bcrypt_total_seconds/md5_total_seconds:,.0f} برابر کندتر!")


def main():
    """
    تابع اصلی
    """
    print("""
    ╔══════════════════════════════════════════════════════════════════╗
    ║                                                                  ║
    ║      🔓 MD5 vs 🛡️ bcrypt - نمایش تفاوت سرعت کراک              ║
    ║                                                                  ║
    ║                   Demo عملی امنیت bcrypt                        ║
    ║                                                                  ║
    ╚══════════════════════════════════════════════════════════════════╝
    """)
    
    input("⏵  برای شروع Enter بزنید...\n")
    
    try:
        # بخش 1: کراک MD5
        crack_md5_demo()
        input("\n⏵  Enter برای ادامه...")
        
        # بخش 2: کراک bcrypt
        crack_bcrypt_demo()
        input("\n⏵  Enter برای ادامه...")
        
        # بخش 3: مقایسه
        comparison_table()
        input("\n⏵  Enter برای ادامه...")
        
        # بخش 4: محاسبات
        calculate_crack_time()
        
        print("\n" + "="*70)
        print("\n  ✅ نتیجه‌گیری:")
        print("  ════════════════")
        print("\n  • MD5 برای امنیت پسورد کاملاً ناامن است")
        print("  • bcrypt امنیت واقعی ارائه می‌دهد")
        print("  • bcrypt هزاران برابر کندتر است (این خوب است!)")
        print("  • همیشه از bcrypt یا Argon2 استفاده کنید")
        print("\n" + "="*70 + "\n")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  متوقف شد.")


if __name__ == "__main__":
    main()
