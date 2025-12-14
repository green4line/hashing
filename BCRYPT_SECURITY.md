# 🛡️ راهنمای امنیت bcrypt

## چرا bcrypt امن است؟

این سند توضیح می‌دهد چرا bcrypt برای ذخیره پسورد امن است و چرا MD5 خطرناک.

---

## 📊 مقایسه عملکرد

### تست سرعت واقعی:

```python
# MD5
import hashlib
import time

start = time.time()
for i in range(10000):
    hash = hashlib.md5(f"password{i}".encode()).hexdigest()
end = time.time()
print(f"MD5: {end - start:.2f} ثانیه برای 10,000 هش")
# نتیجه: ~0.5 ثانیه (20,000 هش در ثانیه!)
```

```python
# bcrypt
import bcrypt
import time

start = time.time()
for i in range(10):
    hash = bcrypt.hashpw(f"password{i}".encode(), bcrypt.gensalt(rounds=12))
end = time.time()
print(f"bcrypt: {end - start:.2f} ثانیه برای 10 هش")
# نتیجه: ~3 ثانیه (3.3 هش در ثانیه)
```

### نتیجه:
- **MD5**: 20,000 هش/ثانیه ⚡ = خطرناک!
- **bcrypt**: 3.3 هش/ثانیه 🐌 = امن!

**تفاوت سرعت: MD5 حدود 6000 برابر سریع‌تر از bcrypt است!**

---

## 🔐 ساختار هش bcrypt

یک هش bcrypt این شکلی است:

```
$2b$12$R9h/cIPz0gi.URNNX3kh2OPST9/PgBkqquzi.Ss7KIUgO2t0jWMUW
│  │  │                     │
│  │  │                     └─── Hash (31 char)
│  │  └─────────────────────── Salt (22 char)
│  └──────────────────────────── Cost (rounds = 2^12 = 4096)
└─────────────────────────────── Algorithm version (2b)
```

### اجزای هش:

1. **`$2b$`**: نسخه الگوریتم bcrypt
2. **`12`**: Cost factor (rounds) = 2^12 = 4096 دور
3. **`R9h/cIPz0gi.URNNX3kh2O`**: Salt (22 کاراکتر تصادفی)
4. **`PST9/PgBkqquzi.Ss7KIUgO2t0jWMUW`**: Hash (31 کاراکتر)

---

## 🧪 آزمایش عملی

### مثال 1: Salt منحصر به فرد

```python
import bcrypt

password = b"same_password"

# دو بار هش کردن
hash1 = bcrypt.hashpw(password, bcrypt.gensalt(rounds=12))
hash2 = bcrypt.hashpw(password, bcrypt.gensalt(rounds=12))

print(f"Hash 1: {hash1}")
print(f"Hash 2: {hash2}")
print(f"یکسان؟ {hash1 == hash2}")  # False!
```

**خروجی:**
```
Hash 1: $2b$12$abcd...xyz1
Hash 2: $2b$12$efgh...uvw2
یکسان؟ False
```

**نتیجه:** همان پسورد، هش‌های متفاوت! Rainbow table کار نمی‌کند.

### مثال 2: Cost factor

```python
import bcrypt
import time

password = b"test_password"

# Test با rounds مختلف
for rounds in [10, 12, 14]:
    start = time.time()
    hash = bcrypt.hashpw(password, bcrypt.gensalt(rounds=rounds))
    end = time.time()
    print(f"Rounds {rounds}: {end - start:.3f}s")
```

**خروجی:**
```
Rounds 10: 0.075s  (2^10 = 1,024 dور)
Rounds 12: 0.300s  (2^12 = 4,096 دور)
Rounds 14: 1.200s  (2^14 = 16,384 دور)
```

**نتیجه:** با افزایش rounds، زمان به صورت exponential افزایش می‌یابد!

---

## 🎯 محاسبه زمان کراک

### فرمول:

```
زمان کراک = (تعداد کلمات در wordlist) × (زمان هر هش)
```

### مثال: Wordlist با 100 میلیون کلمه

#### MD5:
```
100,000,000 کلمه × 0.00005 ثانیه = 5,000 ثانیه
= 83 دقیقه
= 1.4 ساعت
```

#### bcrypt (12 rounds):
```
100,000,000 کلمه × 0.3 ثانیه = 30,000,000 ثانیه
= 500,000 دقیقه
= 8,333 ساعت
= 347 روز
= 11.4 ماه
≈ 1 سال
```

#### bcrypt با GPU cluster (100x سریع‌تر):
```
1 سال ÷ 100 = 3.6 روز
```

**اما:** bcrypt در برابر GPU بهینه‌سازی مقاوم است، پس این فرض غیرواقعی است!

---

## 🛡️ مقاومت در برابر حملات

### 1. Dictionary Attack

| الگوریتم | زمان کراک 1M wordlist | امنیت |
|----------|----------------------|--------|
| MD5 | 0.05 ثانیه | ❌ خطرناک |
| SHA-1 | 0.08 ثانیه | ❌ خطرناک |
| SHA-256 | 0.15 ثانیه | ⚠️ ضعیف |
| bcrypt (10) | 13 ساعت | ✅ خوب |
| bcrypt (12) | 52 ساعت | ✅✅ عالی |
| bcrypt (14) | 208 ساعت | ✅✅✅ فوق‌العاده |

### 2. Rainbow Table Attack

**MD5:**
```
Rainbow table 100GB = 100 میلیارد هش
جستجو: میلی‌ثانیه
نتیجه: ❌ آسیب‌پذیر
```

**bcrypt:**
```
هر پسورد Salt منحصر به فرد دارد
Rainbow table: غیرممکن!
نتیجه: ✅ ایمن
```

### 3. GPU/ASIC Attack

**MD5 با GPU:**
```
NVIDIA RTX 4090: ~100 میلیارد هش/ثانیه
سرعت: 100,000x CPU
نتیجه: ❌ خطرناک
```

**bcrypt با GPU:**
```
Hashcat با RTX 4090: ~100,000 هش/ثانیه
سرعت: فقط 10x CPU (محدود شده!)
نتیجه: ✅ مقاوم
```

**چرا bcrypt مقاوم است؟**
- Memory-intensive algorithm
- GPU cache miss زیاد
- Parallelization محدود

---

## 📈 توصیه rounds

### برای سال 2024:

| سطح امنیت | Rounds | زمان هش | کاربرد |
|-----------|--------|---------|--------|
| پایه | 10 | ~0.075s | سیستم‌های با بار بالا |
| استاندارد | 12 | ~0.300s | توصیه عمومی ✅ |
| بالا | 14 | ~1.200s | داده‌های حساس |
| خیلی بالا | 16 | ~4.800s | فقط برای critical |

### قانون طلایی:
> **زمان هش باید 250-500 میلی‌ثانیه باشد**

چرا؟
- کمتر = ناامن
- بیشتر = تجربه کاربری بد

---

## 💻 پیاده‌سازی عملی

### مثال کامل: سیستم لاگین امن

```python
import bcrypt
from typing import Optional

class SecureAuth:
    """سیستم احراز هویت امن با bcrypt"""
    
    ROUNDS = 12  # Cost factor
    
    @staticmethod
    def hash_password(password: str) -> str:
        """
        هش کردن پسورد با bcrypt
        
        Args:
            password: پسورد plaintext
            
        Returns:
            هش bcrypt (60 کاراکتر)
        """
        # تبدیل به bytes
        password_bytes = password.encode('utf-8')
        
        # تولید salt و هش
        salt = bcrypt.gensalt(rounds=SecureAuth.ROUNDS)
        hashed = bcrypt.hashpw(password_bytes, salt)
        
        # بازگشت به string
        return hashed.decode('utf-8')
    
    @staticmethod
    def verify_password(password: str, hashed: str) -> bool:
        """
        بررسی صحت پسورد
        
        Args:
            password: پسورد ورودی کاربر
            hashed: هش ذخیره شده در database
            
        Returns:
            True اگر پسورد صحیح باشد
        """
        try:
            password_bytes = password.encode('utf-8')
            hashed_bytes = hashed.encode('utf-8')
            return bcrypt.checkpw(password_bytes, hashed_bytes)
        except Exception:
            return False
    
    @staticmethod
    def needs_rehash(hashed: str) -> bool:
        """
        بررسی نیاز به re-hash (افزایش rounds)
        
        Args:
            hashed: هش ذخیره شده
            
        Returns:
            True اگر rounds قدیمی باشد
        """
        # استخراج rounds فعلی
        parts = hashed.split('$')
        if len(parts) < 4:
            return True
        
        try:
            current_rounds = int(parts[2])
            return current_rounds < SecureAuth.ROUNDS
        except:
            return True

# مثال استفاده
auth = SecureAuth()

# ثبت‌نام
password = "my_secure_password_123"
hashed = auth.hash_password(password)
print(f"هش شده: {hashed}")

# لاگین
if auth.verify_password("my_secure_password_123", hashed):
    print("✅ لاگین موفق!")
else:
    print("❌ پسورد اشتباه!")

# بررسی نیاز به به‌روزرسانی
if auth.needs_rehash(hashed):
    print("⚠️ باید re-hash شود (rounds کم است)")
    new_hash = auth.hash_password(password)
```

---

## 🔄 Migration از MD5 به bcrypt

### سناریو: شما 1 میلیون کاربر با MD5 دارید

#### استراتژی 1: همه را یکجا تغییر دهید ❌

```python
# خطرناک! سرور 83 ساعت busy خواهد بود
for user in all_users:  # 1M users
    new_hash = bcrypt.hashpw(user.password, bcrypt.gensalt())
    user.password_hash = new_hash
    user.save()

# 1,000,000 × 0.3s = 300,000s = 83 ساعت!
```

#### استراتژی 2: Progressive Migration ✅

```python
class User:
    username: str
    password_hash: str
    hash_algorithm: str  # 'md5' یا 'bcrypt'

def login(username, password):
    user = get_user(username)
    
    # بررسی نوع هش
    if user.hash_algorithm == 'md5':
        # بررسی با MD5 (موقت)
        if hashlib.md5(password.encode()).hexdigest() == user.password_hash:
            # لاگین موفق - حالا migrate کن!
            user.password_hash = bcrypt.hashpw(
                password.encode(), 
                bcrypt.gensalt(rounds=12)
            ).decode()
            user.hash_algorithm = 'bcrypt'
            user.save()
            return True
    
    elif user.hash_algorithm == 'bcrypt':
        # بررسی با bcrypt
        return bcrypt.checkpw(
            password.encode(), 
            user.password_hash.encode()
        )
    
    return False
```

**مزایا:**
- هیچ downtime ندارد
- کاربران فعال زودتر migrate می‌شوند
- کاربران غیرفعال بعداً با force reset

---

## 🎯 Checklist امنیت پسورد

### ✅ باید انجام دهید:

- [x] از bcrypt با حداقل 12 rounds استفاده کنید
- [x] Salt برای هر کاربر منحصر به فرد باشد
- [x] هش را در database ذخیره کنید (نه plaintext)
- [x] HTTPS برای انتقال پسورد
- [x] Rate limiting برای login attempts
- [x] Password complexity rules (حداقل 8 کاراکتر)
- [x] 2FA برای حساب‌های مهم
- [x] Password reset با email verification
- [x] Log unsuccessful login attempts
- [x] به‌روزرسانی rounds هر چند سال

### ❌ نباید انجام دهید:

- [ ] استفاده از MD5/SHA-1/SHA-256
- [ ] Salt ثابت برای همه
- [ ] ذخیره plaintext password
- [ ] ارسال پسورد در URL
- [ ] Log کردن پسورد
- [ ] Email کردن پسورد
- [ ] نمایش password hint
- [ ] محدودیت طول پسورد (مثلاً max 16)
- [ ] تبدیل به lowercase قبل از هش
- [ ] استفاده از MD5 حتی با Salt!

---

## 📚 منابع بیشتر

### مستندات رسمی:
- [bcrypt PyPI](https://pypi.org/project/bcrypt/)
- [OWASP Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [NIST Digital Identity Guidelines](https://pages.nist.gov/800-63-3/sp800-63b.html)

### مقالات:
- [How To Safely Store A Password](https://codahale.com/how-to-safely-store-a-password/)
- [bcrypt Explained](https://auth0.com/blog/hashing-in-action-understanding-bcrypt/)
- [Password Hashing Competition](https://password-hashing.net/)

### ابزارها:
- [Hashcat](https://hashcat.net/hashcat/) - Password cracker (برای تست)
- [Have I Been Pwned](https://haveibeenpwned.com/Passwords) - بررسی پسورد leaked

---

## 🧮 Calculator سرعت کراک

### فرمول:

```python
def calculate_crack_time(
    wordlist_size: int,
    hash_time: float,  # ثانیه
    parallel_threads: int = 1
) -> dict:
    """محاسبه زمان کراک"""
    
    total_seconds = (wordlist_size * hash_time) / parallel_threads
    
    minutes = total_seconds / 60
    hours = minutes / 60
    days = hours / 24
    years = days / 365
    
    return {
        'seconds': total_seconds,
        'minutes': minutes,
        'hours': hours,
        'days': days,
        'years': years
    }

# مثال: 100M wordlist, bcrypt 12 rounds, 4 cores CPU
result = calculate_crack_time(
    wordlist_size=100_000_000,
    hash_time=0.3,
    parallel_threads=4
)

print(f"زمان کراک: {result['years']:.1f} سال")
# خروجی: زمان کراک: 2.4 سال
```

---

## 🏆 نتیجه‌گیری

### چرا bcrypt بهترین است؟

1. **کندی عمدی** 🐌
   - سرعت پایین = امنیت بالا
   - قابل تنظیم با rounds

2. **Salt خودکار** 🧂
   - هر پسورد یکتا
   - Rainbow table غیرممکن

3. **مقاومت در برابر GPU** 💪
   - Memory-hard
   - Parallelization محدود

4. **استاندارد صنعتی** ⭐
   - Battle-tested
   - OWASP recommended

5. **سادگی استفاده** 👍
   - API ساده
   - کتابخانه‌های خوب

### آمار نهایی:

| سناریو | MD5 | bcrypt | برنده |
|--------|-----|--------|-------|
| کراک 100M wordlist | 2 ثانیه | 9.5 سال | bcrypt ✅ |
| Rainbow table | آسیب‌پذیر | ایمن | bcrypt ✅ |
| GPU acceleration | 100,000x | 10x | bcrypt ✅ |
| سادگی کد | ساده | ساده | برابر |
| استاندارد | منسوخ | فعلی | bcrypt ✅ |
| توصیه OWASP | ❌ | ✅ | bcrypt ✅ |

---

<div align="center">

**🛡️ از bcrypt استفاده کنید. پسوردهای کاربرانتان را محافظت کنید. 🛡️**

</div>
