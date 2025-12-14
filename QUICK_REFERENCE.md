# 🎯 Quick Reference - پروژه Hash Cracking

## 📋 دستورات سریع

### راه‌اندازی اولیه
```bash
# کلون پروژه
git clone <repo>
cd pyhash

# نصب Django
cd vulnerable_site
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# ایجاد دیتابیس
python manage.py migrate

# ایجاد کاربران
python create_sample_users.py       # MD5 users
python create_secure_users.py       # bcrypt users

# اجرای سرور
python manage.py runserver
```

---

## 🌐 لینک‌های مهم

| صفحه | URL | توضیح |
|------|-----|--------|
| 🔴 سایت MD5 | http://127.0.0.1:8000/ | لیست کاربران MD5 |
| 🔐 لاگین MD5 | http://127.0.0.1:8000/login/ | لاگین آسیب‌پذیر |
| 📊 داشبورد MD5 | http://127.0.0.1:8000/dashboard/ | پنل MD5 |
| 🟢 پنل امن | http://127.0.0.1:8000/secure/ | لیست کاربران bcrypt |
| 🔒 لاگین bcrypt | http://127.0.0.1:8000/secure-login/ | لاگین امن |
| 📈 داشبورد امن | http://127.0.0.1:8000/secure-dashboard/ | پنل bcrypt |
| 📊 مقایسه | http://127.0.0.1:8000/comparison/ | MD5 vs bcrypt |
| ⚙️ Hash Generator | http://127.0.0.1:8000/hash-generator/ | تولید هش |

---

## 👥 کاربران تست

### MD5 (آسیب‌پذیر):
| Username | Password | MD5 Hash |
|----------|----------|----------|
| admin | admin123 | `0192023a7bbd73250516f069df18b500` |
| test | password | `5f4dcc3b5aa765d61d8327deb882cf99` |
| user1 | 123456 | `e10adc3949ba59abbe56e057f20f883e` |

### bcrypt (امن):
| Username | Password |
|----------|----------|
| secure_admin | admin123 |
| secure_test | password |

---

## 🔨 دستورات hash_cracker.py

### کرک MD5:
```bash
python hash_cracker.py 5f4dcc3b5aa765d61d8327deb882cf99 wordlist_sample.txt md5
```

### کرک SHA-1:
```bash
python hash_cracker.py [SHA1_HASH] wordlist_sample.txt sha1
```

### تولید هش:
```bash
python hash_cracker.py --generate password md5
python hash_cracker.py --generate password sha1
python hash_cracker.py --generate password sha256
```

---

## 🎬 سناریوی Demo (12 دقیقه)

### بخش 1: آسیب‌پذیری MD5 (4 دقیقه)

1. **نمایش سایت MD5**
   - مراجعه به http://127.0.0.1:8000/
   - نمایش لیست کاربران و هش‌ها
   - کپی هش `test` user: `5f4dcc3b5aa765d61d8327deb882cf99`

2. **کرک زنده**
   ```bash
   python hash_cracker.py 5f4dcc3b5aa765d61d8327deb882cf99 wordlist_sample.txt md5
   ```
   - نمایش سرعت: <1 ثانیه
   - پسورد کرک شده: `password`

3. **لاگین موفق**
   - مراجعه به http://127.0.0.1:8000/login/
   - وارد کردن: test / password
   - نمایش داشبورد

4. **نتیجه**: MD5 در چند ثانیه کرک شد! ❌

---

### بخش 2: امنیت bcrypt (5 دقیقه) ⭐

1. **نمایش پنل امن**
   - مراجعه به http://127.0.0.1:8000/secure/
   - نمایش هش‌های bcrypt (60 کاراکتر)
   - توضیح Salt و rounds

2. **Demo سرعت**
   ```bash
   python bcrypt_vs_md5_demo.py
   ```
   - نمایش MD5: 0.0001s
   - نمایش bcrypt: 0.3s
   - تفاوت 3000 برابری!

3. **صفحه مقایسه**
   - مراجعه به http://127.0.0.1:8000/comparison/
   - نمایش جدول:
     * MD5: 2 ثانیه برای 100M wordlist
     * bcrypt: 9.5 سال!

4. **لاگین امن**
   - مراجعه به http://127.0.0.1:8000/secure-login/
   - وارد کردن: secure_test / password
   - نمایش داشبورد امن

5. **نتیجه**: bcrypt سال‌ها زمان می‌برد! ✅

---

### بخش 3: نتیجه‌گیری (3 دقیقه)

1. **مقایسه نهایی**
   - MD5 vs bcrypt
   - چرا سرعت = خطر
   - اهمیت Salt

2. **توصیه‌ها**
   - همیشه bcrypt
   - حداقل 12 rounds
   - HTTPS

3. **Q&A**

---

## 📊 آمار مهم برای ارائه

### سرعت الگوریتم‌ها:
| الگوریتم | زمان هش | هش/ثانیه |
|----------|---------|----------|
| MD5 | 0.0001s | 10,000 |
| SHA-1 | 0.00015s | 6,666 |
| SHA-256 | 0.0003s | 3,333 |
| **bcrypt** | **0.3s** | **3.3** |

### زمان کرک (100M wordlist):
| الگوریتم | Single CPU | 4 Cores | 100 GPUs |
|----------|-----------|---------|----------|
| MD5 | 2 ثانیه | 0.5 ثانیه | 0.02 ثانیه |
| bcrypt | 9.5 سال | 2.4 سال | 35 روز |

### تفاوت امنیت:
- **MD5**: 100,000,000,000 برابر سریع‌تر از bcrypt
- **bcrypt**: 3,000 برابر کندتر = 3,000 برابر امن‌تر!

---

## 💡 نکات کلیدی ارائه

### 1. مفهوم Hashing:
```
Password → Hash Function → Hash
"password" → MD5 → "5f4dcc3b5aa765d61d8327deb882cf99"
```

### 2. یک‌طرفه بودن:
```
✅ Hash → Password: غیرممکن
✅ Password → Hash: آسان
```

### 3. Dictionary Attack:
```python
for word in wordlist:
    if MD5(word) == target_hash:
        print(f"Found: {word}")
```

### 4. Salt چیست؟
```
بدون Salt:
  MD5("password") = همیشه یکسان

با Salt:
  bcrypt("password" + random_salt) = هر بار متفاوت!
```

### 5. چرا bcrypt کند است؟
```
MD5: 1 دور محاسبه
bcrypt: 4096 دور محاسبه (2^12)

کندی = امنیت! 🛡️
```

---

## 🎨 Visual Aids برای ارائه

### مقایسه سرعت (نمودار):
```
MD5:     ████████████████████████████████████ 10,000 hash/s
SHA-1:   ████████████████████ 6,666 hash/s
SHA-256: ████████ 3,333 hash/s
bcrypt:  █ 3.3 hash/s ← امن! ✅
```

### زمان کرک (نمودار):
```
MD5:     █ 2 seconds
bcrypt:  ████████████████████████████ 9.5 years!
```

---

## 🔑 Key Messages

1. **MD5 = خطرناک!** ❌
   - سرعت بالا
   - بدون Salt
   - در ثانیه کرک می‌شود

2. **bcrypt = امن!** ✅
   - کندی عمدی
   - Salt خودکار
   - سال‌ها زمان کرک

3. **سرعت ≠ خوب!** 
   - در cryptography، کندی = امنیت
   - bcrypt عمداً کند است

4. **همیشه از bcrypt استفاده کنید!** 🛡️
   - استاندارد صنعتی
   - OWASP recommended
   - Battle-tested

---



## 🚀 Quick Setup (یک دستور!)

```bash
# همه‌کاره:
python quick_setup.py
```

این اسکریپت:
1. ✅ نصب dependencies
2. ✅ اجرای migrations
3. ✅ ایجاد کاربران MD5
4. ✅ ایجاد کاربران bcrypt
5. ✅ اجرای سرور

---

## 📖 فایل‌های مستندات

| فایل | محتوا |
|------|-------|
| `README.md` | مستندات اصلی پروژه |
| `PRESENTATION_GUIDE.md` | راهنمای قدم‌به‌قدم ارائه |
| `PRESENTATION_SCENARIO.md` | سناریوی دقیق 12 دقیقه‌ای |
| `BCRYPT_SECURITY.md` | توضیحات فنی bcrypt |
| `COMMANDS.md` | این فایل! |

---

## 🐛 Troubleshooting

### مشکل: "No module named 'bcrypt'"
```bash
pip install bcrypt
```

### مشکل: "no such table: login_app_vulnerableuser"
```bash
python manage.py migrate
```

### مشکل: کاربری وجود ندارد
```bash
python create_sample_users.py
python create_secure_users.py
```

### مشکل: سرور اجرا نمی‌شود
```bash
# بستن سرورهای قبلی
Get-Process -Name python | Stop-Process

# اجرای مجدد
python manage.py runserver
```

---

## 📊 Cheat Sheet - مقایسه سریع

| ویژگی | MD5 | bcrypt |
|-------|-----|--------|
| سال | 1991 | 1999 |
| سرعت | ⚡ خیلی سریع | 🐌 کند |
| Salt | ❌ | ✅ |
| Rounds | 1 | 4096 |
| GPU resistant | ❌ | ✅ |
| OWASP | ⛔ منع | ✅ توصیه |
| کرک 100M | 2s | 9.5y |
| امنیت | 🔴 صفر | 🟢 عالی |

---

<div align="center">


**سرعت در Cryptography = خطر!**  
**کندی در Password Hashing = امنیت!**

**همیشه bcrypt استفاده کن! 🛡️**

</div>
