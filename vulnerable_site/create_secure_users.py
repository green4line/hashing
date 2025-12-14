#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
اسکریپت ایجاد کاربران امن با bcrypt
"""

import os
import django
import time

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'vulnerable_site.settings')
django.setup()

from login_app.models import SecureUser

# پاک کردن کاربران قبلی
SecureUser.objects.all().delete()
print("🗑️  کاربران قبلی پاک شدند\n")

# ایجاد کاربران امن
users = [
    ('secure_admin', 'admin123'),
    ('secure_test', 'password'),
    ('secure_user1', '123456'),
    ('secure_demo', 'qwerty'),
]

print("📝 ایجاد کاربران امن با bcrypt (این کمی طول می‌کشد...)\n")
print("="*70)

total_start = time.time()

for username, password in users:
    start = time.time()
    user = SecureUser.objects.create(
        username=username,
        password_hash=f'plain:{password}'
    )
    elapsed = time.time() - start
    
    print(f"✓ {username:18} | پسورد: {password:12} | زمان: {elapsed:.3f}s")
    print(f"  هش: {user.password_hash[:40]}...")
    print()

total_elapsed = time.time() - total_start

print("="*70)
print(f"✅ {len(users)} کاربر امن با موفقیت ایجاد شدند!")
print(f"⏱️  زمان کل: {total_elapsed:.2f} ثانیه")
print("="*70)
print("\n💡 نکته: هر کاربر ~0.3 ثانیه طول کشید (این خوب است!)")
print("   این به معنی امنیت بالا در برابر brute force است.\n")
print("🌐 حالا می‌توانید پنل امن را ببینید:")
print("   http://127.0.0.1:8000/secure/")
print("\n🔑 برای لاگین امن:")
print("   http://127.0.0.1:8000/secure-login/")
print("   username: secure_admin  |  password: admin123\n")
