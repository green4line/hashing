#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
تست ساده برای دیباگ کردن لاگین
"""

import requests
import re

def test_login():
    url = "http://127.0.0.1:8000/login/"
    username = "admin"
    password = "admin123"
    
    print("🔍 تست لاگین...")
    print(f"URL: {url}")
    print(f"Username: {username}")
    print(f"Password: {password}\n")
    
    try:
        # ایجاد session
        session = requests.Session()
        
        # GET request
        print("1️⃣ ارسال GET request...")
        response = session.get(url, timeout=5)
        print(f"   Status: {response.status_code}")
        print(f"   Cookies: {dict(session.cookies)}")
        
        # استخراج CSRF token
        csrf_token = session.cookies.get('csrftoken', '')
        print(f"   CSRF از Cookie: {csrf_token[:20]}..." if csrf_token else "   CSRF از Cookie: ندارد")
        
        # اگر از HTML نیاز داشت
        if not csrf_token:
            match = re.search(r'name=["\']csrfmiddlewaretoken["\']\s+value=["\'](.*?)["\']', response.text)
            if match:
                csrf_token = match.group(1)
                print(f"   CSRF از HTML: {csrf_token[:20]}...")
        
        # آماده‌سازی data
        data = {
            'username': username,
            'password': password,
        }
        
        if csrf_token:
            data['csrfmiddlewaretoken'] = csrf_token
        
        headers = {
            'Referer': url,
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
        }
        
        if csrf_token:
            headers['X-CSRFToken'] = csrf_token
        
        # POST request
        print("\n2️⃣ ارسال POST request...")
        print(f"   Data: {data}")
        
        response = session.post(url, data=data, headers=headers, allow_redirects=False, timeout=5)
        
        print(f"   Status: {response.status_code}")
        print(f"   Location: {response.headers.get('Location', 'ندارد')}")
        
        # بررسی موفقیت
        if response.status_code == 302:
            location = response.headers.get('Location', '')
            print(f"\n✅ Redirect شد به: {location}")
            
            if 'dashboard' in location.lower():
                print("🎯 لاگین موفق!")
                return True
            else:
                print("❌ لاگین ناموفق - redirect به جای دیگه")
                return False
        else:
            print(f"\n❌ Status Code {response.status_code}")
            
            # چاپ بخشی از پاسخ
            if len(response.text) > 0:
                print(f"\nبخشی از پاسخ:")
                print(response.text[:500])
            
            return False
            
    except Exception as e:
        print(f"\n❌ خطا: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    result = test_login()
    
    if result:
        print("\n" + "="*50)
        print("✅ تست موفق - اسکریپت کراک باید کار کنه!")
        print("="*50)
    else:
        print("\n" + "="*50)
        print("❌ تست ناموفق - باید مشکل رو پیدا کنیم")
        print("="*50)
