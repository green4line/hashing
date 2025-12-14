#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
bcrypt Salt Demonstration
نمایش عملی Salt و نحوه کار bcrypt
"""

import bcrypt
import hashlib

def print_separator():
    print("=" * 80)

def demonstrate_md5():
    """نمایش رفتار MD5 - همیشه هش یکسان"""
    print("\n🔴 MD5 Hashing (بدون Salt)")
    print_separator()
    
    password = "admin"
    print(f"پسورد: {password}\n")
    
    # 5 بار هش کردن
    for i in range(1, 6):
        hash_md5 = hashlib.md5(password.encode()).hexdigest()
        print(f"تلاش #{i}: {hash_md5}")
    
    print("\n⚠️  نتیجه: همه هش‌ها یکسان هستند!")
    print("⚠️  مشکل: هکر می‌تواند از Rainbow Table استفاده کند")

def demonstrate_bcrypt():
    """نمایش رفتار bcrypt - هر بار هش متفاوت"""
    print("\n\n🟢 bcrypt Hashing (با Salt)")
    print_separator()
    
    password = "admin"
    print(f"پسورد: {password}\n")
    
    hashes = []
    
    # 5 بار هش کردن
    for i in range(1, 6):
        salt = bcrypt.gensalt()
        hash_bcrypt = bcrypt.hashpw(password.encode(), salt)
        hashes.append(hash_bcrypt)
        
        # تجزیه هش
        hash_str = hash_bcrypt.decode('utf-8')
        parts = hash_str.split('$')
        
        print(f"\nتلاش #{i}:")
        print(f"  هش کامل: {hash_str}")
        print(f"  نسخه: {parts[1]}")
        print(f"  Cost: {parts[2]}")
        print(f"  Salt (22 کاراکتر اول): {parts[3][:22]}")
        print(f"  Hash (31 کاراکتر): {parts[3][22:]}")
    
    print("\n✅ نتیجه: همه هش‌ها متفاوت هستند!")
    print("✅ دلیل: هر کدام Salt منحصر به فرد دارند")
    
    return hashes

def demonstrate_verification(hashes):
    """نمایش نحوه تأیید پسورد"""
    print("\n\n🔍 تأیید پسورد (Password Verification)")
    print_separator()
    
    password = "admin"
    wrong_password = "admin123"
    
    print(f"پسورد صحیح: {password}")
    print(f"پسورد اشتباه: {wrong_password}\n")
    
    # تست با اولین هش
    stored_hash = hashes[0]
    print(f"هش ذخیره شده: {stored_hash.decode('utf-8')}\n")
    
    # تست پسورد صحیح
    result_correct = bcrypt.checkpw(password.encode(), stored_hash)
    print(f"آیا '{password}' با هش مطابقت دارد؟ {result_correct} ✅")
    
    # تست پسورد اشتباه
    result_wrong = bcrypt.checkpw(wrong_password.encode(), stored_hash)
    print(f"آیا '{wrong_password}' با هش مطابقت دارد؟ {result_wrong} ❌")
    
    print("\n🎯 چگونه bcrypt می‌فهمد؟")
    print("  1. Salt را از هش ذخیره شده استخراج می‌کند")
    print("  2. همان Salt را با پسورد ورودی ترکیب می‌کند")
    print("  3. دوباره هش می‌کند")
    print("  4. هش جدید را با هش ذخیره شده مقایسه می‌کند")

def demonstrate_rainbow_table_attack():
    """نمایش حمله Rainbow Table"""
    print("\n\n⚔️  حمله Rainbow Table")
    print_separator()
    
    # شبیه‌سازی Rainbow Table
    rainbow_table = {
        hashlib.md5(b"admin").hexdigest(): "admin",
        hashlib.md5(b"password").hexdigest(): "password",
        hashlib.md5(b"123456").hexdigest(): "123456",
        hashlib.md5(b"admin123").hexdigest(): "admin123",
    }
    
    print("🔴 حمله به MD5:")
    print(f"Rainbow Table با {len(rainbow_table)} ورودی آماده شده\n")
    
    target_hash = hashlib.md5(b"admin").hexdigest()
    print(f"هش هدف: {target_hash}")
    
    if target_hash in rainbow_table:
        print(f"✅ کرک شد! پسورد: {rainbow_table[target_hash]}")
        print("⏱️  زمان: < 0.001 ثانیه (جستجوی فوری در جدول)")
    
    print("\n\n🟢 حمله به bcrypt:")
    password = "admin"
    bcrypt_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    print(f"هش هدف: {bcrypt_hash.decode('utf-8')}")
    print("\n❌ Rainbow Table کار نمی‌کند!")
    print("  دلیل: هر هش Salt منحصر به فرد دارد")
    print("  راه حل هکر: باید brute force کند (خیلی کند)")

def demonstrate_cost_factor():
    """نمایش Cost Factor و تأثیر آن بر سرعت"""
    print("\n\n⚙️  Cost Factor (تعداد دور هش)")
    print_separator()
    
    import time
    
    password = "admin"
    costs = [4, 8, 12]
    
    print("هر چه Cost بالاتر، هش کردن کندتر می‌شود:\n")
    
    for cost in costs:
        start = time.time()
        salt = bcrypt.gensalt(rounds=cost)
        bcrypt.hashpw(password.encode(), salt)
        elapsed = time.time() - start
        
        iterations = 2 ** cost
        print(f"Cost {cost}: {iterations:>6} تکرار → {elapsed:.4f} ثانیه")
    
    print("\n🎯 توصیه: Cost 12 یا بالاتر برای امنیت بالا")
    print("   (هش کردن کند می‌شود ولی brute force خیلی کندتر)")

def main():
    print("\n" + "=" * 80)
    print("🎓 آموزش کامل bcrypt و Salt")
    print("=" * 80)
    
    # 1. مقایسه MD5
    demonstrate_md5()
    
    # 2. نمایش bcrypt
    hashes = demonstrate_bcrypt()
    
    # 3. نحوه تأیید
    demonstrate_verification(hashes)
    
    # 4. حمله Rainbow Table
    demonstrate_rainbow_table_attack()
    
    # 5. Cost Factor
    demonstrate_cost_factor()
    
    print("\n\n" + "=" * 80)
    print("📚 خلاصه:")
    print("=" * 80)
    print("""
✅ bcrypt هر بار Salt تصادفی تولید می‌کند
✅ Salt داخل خود هش ذخیره می‌شود
✅ برای تأیید، bcrypt همان Salt را استخراج می‌کند
✅ Rainbow Table علیه bcrypt کار نمی‌کند
✅ Cost Factor سرعت را کنترل می‌کند
✅ bcrypt برای ذخیره پسورد ایمن‌تر از MD5 است

⚠️  MD5 برای پسورد استفاده نکنید! فقط برای checksum فایل‌ها
🛡️  bcrypt یا Argon2 برای پسوردها استفاده کنید
    """)
    print("=" * 80 + "\n")

if __name__ == "__main__":
    main()
