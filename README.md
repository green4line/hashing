# 🔐 پروژه کرکر هش MD5/SHA-1 با Dictionary Attack

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Django](https://img.shields.io/badge/Django-4.2-green)
![License](https://img.shields.io/badge/License-Educational-yellow)
![Security](https://img.shields.io/badge/Security-Vulnerable_By_Design-red)

**پروژه آموزشی درس طراحی و پیاده‌سازی زبان‌های برنامه‌سازی**

*⚠️ برای اهداف آموزشی و اخلاقی (White Hat) - استفاده مسئولانه*

</div>

---

## 📋 فهرست مطالب

- [درباره پروژه](#-درباره-پروژه)
- [ویژگی‌ها](#-ویژگیها)
- [نصب و راه‌اندازی](#-نصب-و-راهاندازی)
- [نحوه استفاده](#-نحوه-استفاده)
- [معماری پروژه](#-معماری-پروژه)
- [Demo و نمایش](#-demo-و-نمایش)
- [Deploy روی Railway](#-deploy-روی-railway)
- [مفاهیم آموزشی](#-مفاهیم-آموزشی)
- [هشدارهای امنیتی](#-هشدارهای-امنیتی)

---

## 🎯 درباره پروژه

این پروژه یک ابزار آموزشی برای نمایش **آسیب‌پذیری‌های هش‌های رمزنگاری ضعیف** (MD5 و SHA-1) و **حملات Dictionary Attack** است، همراه با **نمایش عملی امنیت bcrypt** به عنوان راه‌حل صحیح.

### اهداف پروژه:
1. 📚 **آموزش مفاهیم Hashing** و اهمیت آن در امنیت
2. 🔓 **نمایش عملی حملات Dictionary Attack** روی MD5
3. 🛡️ **نمایش امنیت bcrypt** و مقایسه با MD5
4. 💻 **پیاده‌سازی دو سیستم: آسیب‌پذیر و امن**
5. 🎓 **تجربه عملی White Hat Hacking**

---

## ✨ ویژگی‌ها

### 1️⃣ ابزار Hash Cracker (`hash_cracker.py`)
- ✅ پشتیبانی از MD5, SHA-1, SHA-256
- ✅ Dictionary Attack با سرعت بالا
- ✅ نمایش پیشرفت و آمار لحظه‌ای
- ✅ تولید هش از پسورد
- ✅ رابط خط فرمان (CLI) کاربرپسند

### 2️⃣ سایت Django - دو نسخه!

#### 🔴 نسخه آسیب‌پذیر (MD5):
- 🌐 صفحه لاگین وردپرس-مانند
- 🔐 ذخیره‌سازی پسورد با هش MD5 (عمداً ناامن)
- 📊 نمایش لیست کاربران و هش‌های آنها
- ⚙️ ابزار تولید هش آنلاین

#### 🟢 نسخه امن (bcrypt):
- 🛡️ پنل لاگین امن با bcrypt
- 🔐 هش با Salt و 12 rounds
- 📊 نمایش مقایسه عملی MD5 vs bcrypt
- ⏱️ نمایش تفاوت زمان کرک
- 🎨 رابط کاربری زیبا و آموزنده

### 3️⃣ Wordlist نمونه
- 📝 شامل پسوردهای رایج (rockyou-like)
- 🇮🇷 شامل کلمات فارسی
- 🔢 شامل ترکیبات عددی و الفبایی

---

## 🚀 نصب و راه‌اندازی

### پیش‌نیازها:
- Python 3.11+
- pip
- virtualenv (اختیاری ولی توصیه می‌شود)

### مرحله 1: کلون کردن پروژه
\`\`\`bash
git clone <repository-url>
cd pyhash
\`\`\`

### مرحله 2: نصب Hash Cracker
\`\`\`bash
# استفاده مستقیم (نیاز به نصب ندارد)
python hash_cracker.py --help
\`\`\`

### مرحله 3: راه‌اندازی Django
\`\`\`bash
cd vulnerable_site

# ایجاد محیط مجازی
python -m venv venv
venv\\Scripts\\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# نصب وابستگی‌ها
pip install -r requirements.txt

# اجرای Migrations
python manage.py makemigrations
python manage.py migrate

# ایجاد Superuser (اختیاری)
python manage.py createsuperuser

# اجرای سرور
python manage.py runserver
\`\`\`

سایت روی `http://127.0.0.1:8000` در دسترس خواهد بود.

---

## 💡 نحوه استفاده

### استفاده از Hash Cracker

#### 1. تولید هش از یک پسورد:
```bash
python hash_cracker.py --generate password123 md5
```
خروجی:
```
[+] پسورد: password123
[+] MD5 Hash: 482c811da5d5b4bc6d497ffa98491e38
```

#### 2. کرک کردن هش MD5:
```bash
python hash_cracker.py 5f4dcc3b5aa765d61d8327deb882cf99 wordlist_sample.txt md5
```
خروجی:
```
[*] شروع حمله دیکشنری...
[*] الگوریتم: MD5
[*] هش هدف: 5f4dcc3b5aa765d61d8327deb882cf99

============================================================
[+] ✓ هش کرک شد!
[+] پسورد: password
[+] تعداد تلاش‌ها: 1
[+] زمان صرف شده: 0.01 ثانیه
============================================================
```

### استفاده از سایت Django

#### نسخه آسیب‌پذیر (MD5):
```bash
cd vulnerable_site
python manage.py runserver
```
مراجعه به:
- http://127.0.0.1:8000/ - صفحه اصلی و لیست کاربران
- http://127.0.0.1:8000/login/ - لاگین MD5
- http://127.0.0.1:8000/dashboard/ - داشبورد

**کاربران MD5:**

| نام کاربری | پسورد | هش MD5 |
|------------|--------|---------|
| admin | admin123 | `0192023a7bbd73250516f069df18b500` |
| test | password | `5f4dcc3b5aa765d61d8327deb882cf99` |
| user1 | 123456 | `e10adc3949ba59abbe56e057f20f883e` |

#### نسخه امن (bcrypt):
```bash
cd vulnerable_site
python create_secure_users.py  # ایجاد کاربران bcrypt
python manage.py runserver
```
مراجعه به:
- http://127.0.0.1:8000/secure/ - پنل امن
- http://127.0.0.1:8000/secure-login/ - لاگین bcrypt
- http://127.0.0.1:8000/comparison/ - مقایسه MD5 vs bcrypt
- http://127.0.0.1:8000/hash-generator/ - تولید هش (MD5/SHA-1/SHA-256/bcrypt)

**کاربران bcrypt:**

| نام کاربری | پسورد | نوع هش |
|------------|--------|---------|
| secure_admin | admin123 | bcrypt ($2b$12$...) |
| secure_test | password | bcrypt ($2b$12$...) |

---

## 🏗️ معماری پروژه

```
pyhash/
├── hash_cracker.py              # اسکریپت اصلی کرکر هش
├── wordlist_sample.txt          # Wordlist نمونه
├── bcrypt_vs_md5_demo.py        # Demo مقایسه سرعت
├── demo_presentation.py         # Demo خودکار ارائه
├── create_sample_users.py       # ایجاد کاربران MD5
├── create_secure_users.py       # ایجاد کاربران bcrypt
├── quick_setup.py               # Setup سریع
├── README.md                    # مستندات اصلی
├── PRESENTATION_GUIDE.md        # راهنمای ارائه
├── PRESENTATION_SCENARIO.md     # سناریوی 12 دقیقه‌ای
├── COMMANDS.md                  # دستورات سریع
├── vulnerable_site/             # پروژه Django
│   ├── manage.py
│   ├── requirements.txt         # bcrypt + Django
│   ├── Procfile                 # Railway deployment
│   ├── runtime.txt              # Python 3.11
│   ├── vulnerable_site/         # تنظیمات اصلی
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── login_app/               # اپلیکیشن لاگین
│   │   ├── models.py            # VulnerableUser + SecureUser
│   │   ├── views.py             # Dual login + comparison
│   │   ├── urls.py
│   │   ├── admin.py
│   │   └── migrations/
│   │       ├── 0001_initial.py     # VulnerableUser
│   │       └── 0002_secureuser.py  # SecureUser
│   └── templates/               # تمپلیت‌های HTML
│       ├── base.html            # Template اصلی با منوی 6 بخشی
│       ├── index.html           # لیست کاربران MD5
│       ├── login.html           # لاگین MD5
│       ├── dashboard.html       # داشبورد MD5
│       ├── secure_panel.html    # لیست کاربران bcrypt
│       ├── secure_login.html    # لاگین bcrypt
│       ├── secure_dashboard.html # داشبورد bcrypt
│       ├── comparison.html      # مقایسه MD5 vs bcrypt
│       └── hash_generator.html  # تولید هش (4 الگوریتم)
```

---

## 🎬 Demo و نمایش

### سناریوی ارائه پیشنهادی (12 دقیقه):

#### بخش 1: نمایش آسیب‌پذیری MD5 (4 دقیقه)
1. **توضیح Hashing** و چرا MD5 ضعیف است
2. **نمایش سایت آسیب‌پذیر** - لیست هش‌های MD5
3. **کرک زنده** با hash_cracker.py
4. **لاگین موفق** با پسورد کرک شده
5. **نتیجه:** MD5 در چند ثانیه کرک شد!

#### بخش 2: نمایش امنیت bcrypt (5 دقیقه) ⭐ **کلیدی!**
1. **نمایش پنل امن** - هش‌های bcrypt با Salt
2. **تلاش برای کرک** - نمایش کندی bcrypt
3. **صفحه مقایسه** - MD5 vs bcrypt
4. **لاگین امن** - تجربه سیستم امن
5. **نتیجه:** bcrypt سال‌ها زمان می‌برد!

#### بخش 3: نتیجه‌گیری (3 دقیقه)
1. **مقایسه نهایی** - جدول مقایسه
2. **توصیه‌های امنیتی** - استفاده از bcrypt/Argon2
3. **Q&A**

### دستورات Demo:

**قدم 1: اجرای سرور**
\`\`\`bash
cd vulnerable_site
python manage.py runserver
\`\`\`

**قدم 2: کرک MD5**
\`\`\`bash
python hash_cracker.py 5f4dcc3b5aa765d61d8327deb882cf99 wordlist_sample.txt md5
\`\`\`

**قدم 3: Demo bcrypt**
\`\`\`bash
python bcrypt_vs_md5_demo.py
\`\`\`

**صفحات مهم:**
- http://127.0.0.1:8000 - سایت MD5
- http://127.0.0.1:8000/secure/ - پنل امن bcrypt
- http://127.0.0.1:8000/comparison/ - مقایسه کامل
- http://127.0.0.1:8000/hash-generator/ - تولید هش

> 📖 برای جزئیات کامل، `PRESENTATION_SCENARIO.md` را ببینید

---

## ☁️ Deploy روی Railway

### مرحله 1: آماده‌سازی
فایل‌های زیر از قبل آماده شده‌اند:
- `requirements.txt` ✅
- `Procfile` ✅
- `runtime.txt` ✅

### مرحله 2: Deploy
1. ایجاد حساب در [Railway](https://railway.app)
2. Connect کردن GitHub Repository
3. انتخاب پوشه `vulnerable_site`
4. Railway به صورت خودکار deploy می‌کند

### مرحله 3: تنظیمات
در `settings.py`:
\`\`\`python
ALLOWED_HOSTS = ['*']  # یا دامنه Railway
DEBUG = False  # در production
\`\`\`

### مرحله 4: دستورات Post-Deploy
\`\`\`bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
\`\`\`

---

## 📚 مفاهیم آموزشی

### 1. Cryptographic Hash Functions
- **تعریف**: تابعی که ورودی دلخواه را به خروجی با طول ثابت تبدیل می‌کند
- **ویژگی‌ها**:
  - یک‌طرفه بودن (One-way)
  - مقاومت در برابر Collision
  - Deterministic (یک ورودی = یک خروجی)

### 2. MD5 (Message Digest 5)
- 📅 سال 1991
- 🔢 خروجی: 128 بیت (32 کاراکتر hex)
- ⚡ سرعت: ~0.0001 ثانیه
- ❌ **منسوخ شده** - استفاده نکنید!
- ⚠️ آسیب‌پذیری‌ها:
  - Collision attacks
  - سرعت بالا (نقطه ضعف!)
  - Rainbow tables
  - **100M wordlist در 2 ثانیه کرک می‌شود!**

### 3. bcrypt (Blowfish Crypt) ✅
- 📅 سال 1999
- 🔢 خروجی: 60 کاراکتر
- 🐌 سرعت: ~0.3 ثانیه (عمداً کند!)
- ✅ **امن و توصیه شده**
- 🛡️ ویژگی‌های امنیتی:
  - Salt منحصر به فرد برای هر پسورد
  - Cost factor قابل تنظیم (rounds)
  - مقاوم در برابر GPU/ASIC attacks
  - **100M wordlist در 9.5 سال کرک می‌شود!**

### 4. Dictionary Attack
```
برای هر کلمه در wordlist:
    hash_attempt = H(کلمه)
    اگر hash_attempt == target_hash:
        پیدا شد! ✓
```

**چرا روی MD5 کار می‌کند؟**
- هر هش 0.0001 ثانیه → 10,000 هش در ثانیه
- Wordlist 100M → تنها 2 ثانیه!

**چرا روی bcrypt کار نمی‌کند؟**
- هر هش 0.3 ثانیه → 3.3 هش در ثانیه
- Wordlist 100M → 9.5 سال! 💪

### 5. Salt چیست؟
```python
# بدون Salt (آسیب‌پذیر)
hash1 = MD5("password")  # 5f4dcc3b5aa765d61d8327deb882cf99
hash2 = MD5("password")  # 5f4dcc3b5aa765d61d8327deb882cf99
# یکسان! Rainbow table کار می‌کند

# با Salt (امن)
salt1 = random()
hash1 = bcrypt("password" + salt1)  # $2b$12$abc...xyz
salt2 = random()
hash2 = bcrypt("password" + salt2)  # $2b$12$def...uvw
# متفاوت! Rainbow table کار نمی‌کند
```

### 6. مقایسه عملی

| ویژگی | MD5 | bcrypt |
|-------|-----|--------|
| سال ساخت | 1991 | 1999 |
| سرعت هش | 0.0001s | 0.3s |
| Salt | ❌ | ✅ |
| Rounds | - | 12 (قابل تنظیم) |
| طول هش | 32 char | 60 char |
| کرک 100M | 2 ثانیه | 9.5 سال |
| GPU speedup | 1000x faster | محدود |
| وضعیت امنیت | 🔴 خطرناک | 🟢 امن |
| استفاده | ⛔ NEVER! | ✅ توصیه |

---

## ⚠️ هشدارهای امنیتی

### 🚫 چه کارهایی نباید انجام داد:

1. **هرگز از MD5/SHA-1 برای پسورد استفاده نکنید**
   - این الگوریتم‌ها منسوخ شده‌اند
   - در چند ثانیه قابل کرک هستند
   - حتی SHA-256 برای پسورد مناسب نیست!

2. **هرگز بدون Salt هش نکنید**
   - Rainbow tables شما را نابود می‌کند
   - هر کاربر باید Salt منحصر به فرد داشته باشد

3. **این پروژه را در محیط واقعی استفاده نکنید**
   - عمداً آسیب‌پذیر است
   - فقط برای آموزش

4. **از الگوریتم‌های سریع برای پسورد استفاده نکنید**
   - سرعت = دشمن امنیت
   - bcrypt عمداً کند است

### ✅ راه‌حل‌های امن:

#### 1️⃣ bcrypt (توصیه اول) ⭐
```python
import bcrypt

# هش کردن
password = b"my_password"
salt = bcrypt.gensalt(rounds=12)  # 12 rounds = امن
hashed = bcrypt.hashpw(password, salt)

# بررسی پسورد
if bcrypt.checkpw(password, hashed):
    print("✅ صحیح است!")
else:
    print("❌ اشتباه است!")
```

**مزایا:**
- Salt خودکار
- Cost factor قابل افزایش
- مقاوم در برابر GPU
- استاندارد صنعتی

#### 2️⃣ Argon2 (مدرن‌ترین)
```python
from argon2 import PasswordHasher

ph = PasswordHasher()
hash = ph.hash("my_password")

# بررسی
try:
    ph.verify(hash, "my_password")
    print("✅ صحیح است!")
except:
    print("❌ اشتباه است!")
```

**مزایا:**
- برنده مسابقه Password Hashing Competition 2015
- مقاوم‌ترین در برابر GPU/ASIC
- Memory-hard algorithm

#### 3️⃣ PBKDF2 (استاندارد Python)
```python
from hashlib import pbkdf2_hmac
import os

salt = os.urandom(32)  # 32 بایت تصادفی
hash = pbkdf2_hmac(
    'sha256',
    b'my_password',
    salt,
    100000  # تعداد iterations
)
```

### 📋 قوانین طلایی امنیت پسورد:

1. ✅ **bcrypt با حداقل 12 rounds**
2. ✅ **هر کاربر Salt منحصر به فرد**
3. ✅ **هرگز plaintext ذخیره نکنید**
4. ✅ **با پیشرفت CPU، rounds را افزایش دهید**
5. ✅ **از HTTPS برای انتقال پسورد استفاده کنید**
6. ❌ **هرگز MD5/SHA-1/SHA-256 برای پسورد**
7. ❌ **هرگز پسورد را log نکنید**
8. ❌ **هرگز پسورد را email نکنید**

---

## 🎓 نتایج یادگیری

بعد از این پروژه یاد می‌گیرید:

1. ✅ **مفاهیم Hashing** - One-way functions, collision resistance
2. ✅ **تفاوت الگوریتم‌های امن و ناامن** - MD5 vs bcrypt
3. ✅ **نحوه انجام Dictionary Attack** - عملی و واقعی
4. ✅ **اهمیت Salt** - چرا هر کاربر باید Salt منحصر به فرد داشته باشد
5. ✅ **Key Derivation Functions (KDF)** - bcrypt, Argon2, PBKDF2
6. ✅ **پیاده‌سازی authentication دو سطحی با Django** - Vulnerable & Secure
7. ✅ **Deploy کردن وب‌اپلیکیشن روی Railway**
8. ✅ **اصول White Hat Hacking** - Ethical hacking
9. ✅ **تفاوت سرعت الگوریتم‌ها** - چرا کندی = امنیت
10. ✅ **Best practices امنیت پسورد** - OWASP guidelines

### 💪 مهارت‌های کسب شده:

#### فنی:
- Python programming
- Django framework
- Cryptography basics
- Database design (SQLite)
- Web security
- CLI tool development

#### امنیتی:
- Vulnerability assessment
- Password cracking techniques
- Secure authentication
- Hash function selection
- Salt generation

#### نرم‌افزاری:
- Git & GitHub
- Virtual environments
- Deployment (Railway)
- Documentation
- Presentation skills

---

## 📊 آمار پروژه

| قابلیت | MD5/SHA | bcrypt |
|--------|---------|--------|
| Hash Cracker CLI | ✅ (MD5/SHA-1/SHA-256) | ⏱️ نمایش کندی |
| Django Login System | ✅ آسیب‌پذیر | ✅ امن |
| User Model | ✅ VulnerableUser | ✅ SecureUser |
| Dashboard | ✅ | ✅ |
| Hash Generator | ✅ | ✅ |
| Comparison Page | - | ✅ |
| Demo Scripts | ✅ | ✅ |
| Documentation | ✅ 4 فایل راهنما | - |
| Railway Ready | ✅ | ✅ |
| Beautiful UI | ✅ | ✅ |

### آمار کد:

- **Python files**: 9 فایل
- **Django templates**: 8 فایل
- **Documentation**: 4 فایل (README + 3 راهنما)
- **Total lines**: ~2000+ خط کد
- **Dependencies**: Django 4.2.7, bcrypt 4.1.1
- **Database models**: 2 (VulnerableUser + SecureUser)

---

## 🤝 مشارکت

این پروژه برای اهداف آموزشی است. اگر پیشنهاد یا بهبودی دارید:

1. Fork کنید
2. Feature branch بسازید
3. Commit کنید
4. Push کنید
5. Pull Request بزنید

---

## 📄 مجوز

این پروژه صرفاً برای **اهداف آموزشی** ساخته شده است.

**⚠️ هشدار:** استفاده غیرمسئولانه از این ابزار غیرقانونی است. فقط روی سیستم‌های خودتان تست کنید.

---

👨‍💻 **White Hat Hacker Project**

---

## 🔗 منابع مفید

- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [Why MD5 is Broken](https://www.avira.com/en/blog/md5-the-broken-algorithm)
- [bcrypt Documentation](https://pypi.org/project/bcrypt/)
- [Django Security](https://docs.djangoproject.com/en/4.2/topics/security/)

---

<div align="center">

**⭐ اگر این پروژه برایتان مفید بود، ستاره بدهید!**

Made with 🔐 & 💻 for ethical hacking education

</div>
