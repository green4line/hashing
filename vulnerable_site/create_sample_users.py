#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
اسکریپت ایجاد کاربران نمونه
"""

import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'vulnerable_site.settings')
django.setup()

from login_app.models import VulnerableUser

# پاک کردن کاربران قبلی
VulnerableUser.objects.all().delete()
print("🗑️  کاربران قبلی پاک شدند")

# ایجاد کاربران نمونه
users = [
    ('admin', 'admin123'),
    ('test', 'password'),
    ('user1', '123456'),
    ('hacker', 'qwerty'),
    ('demo', 'letmein'),
]

print("\n📝 ایجاد کاربران نمونه...\n")

for username, password in users:
    user = VulnerableUser.objects.create(
        username=username,
        password_hash=f'plain:{password}'
    )
    print(f"✓ {username:10} | پسورد: {password:15} | هش: {user.password_hash}")

print("\n" + "="*70)
print(f"✅ {len(users)} کاربر با موفقیت ایجاد شدند!")
print("="*70)
print("\n🌐 حالا می‌توانید سرور را اجرا کنید:")
print("   python manage.py runserver")
print("\n🔑 برای لاگین از این کاربران استفاده کنید:")
print("   username: admin  |  password: admin123")
print("   username: test   |  password: password")
print()
