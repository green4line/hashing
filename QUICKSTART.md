# 🚀 شروع سریع - Quick Start

## راه‌اندازی در 2 دقیقه!

### 1️⃣ نصب و راه‌اندازی
```bash
cd vulnerable_site
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python create_sample_users.py
python create_secure_users.py
python manage.py runserver
```

### 2️⃣ مراجعه به سایت
- 🌐 **سایت اصلی MD5**: http://127.0.0.1:8000/
- 🔒 **پنل امن bcrypt**: http://127.0.0.1:8000/secure/
- 📊 **مقایسه**: http://127.0.0.1:8000/comparison/

### 3️⃣ تست کرک MD5
```bash
# از root پروژه
python hash_cracker.py 5f4dcc3b5aa765d61d8327deb882cf99 wordlist_sample.txt md5
```
نتیجه: **password** (در کمتر از 1 ثانیه!)

### 4️⃣ Demo bcrypt
```bash
python bcrypt_vs_md5_demo.py
```
نتیجه: **bcrypt 30,000x کندتر** = امن! ✅

---

## 🎯 برای ارائه

### فایل‌های مهم:
1. **PRESENTATION_SCENARIO.md** - سناریوی دقیق 12 دقیقه‌ای
2. **QUICK_REFERENCE.md** - مرجع سریع دستورات
3. **BCRYPT_SECURITY.md** - توضیحات فنی bcrypt

### کاربران تست:

#### MD5 (آسیب‌پذیر):
- admin / admin123
- test / password
- user1 / 123456

#### bcrypt (امن):
- secure_admin / admin123
- secure_test / password

---

