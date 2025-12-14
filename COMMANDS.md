# راهنمای سریع - دستورات مهم

## نصب و راه‌اندازی اولیه

```powershell
# نصب Django
cd vulnerable_site
pip install -r requirements.txt

# اجرای migrations
python manage.py makemigrations
python manage.py migrate

# ایجاد کاربران نمونه
python manage.py shell
```

در shell:
```python
from login_app.models import VulnerableUser
VulnerableUser.objects.create(username='admin', password_hash='plain:admin123')
VulnerableUser.objects.create(username='test', password_hash='plain:password')
VulnerableUser.objects.create(username='user1', password_hash='plain:123456')
exit()
```

## اجرای سرور Django
```powershell
cd vulnerable_site
python manage.py runserver
```
سپس مراجعه به: http://127.0.0.1:8000

## استفاده از Hash Cracker

### تولید هش
```powershell
python hash_cracker.py --generate password md5
python hash_cracker.py --generate admin123 md5
python hash_cracker.py --generate test123 sha1
```

### کرک هش
```powershell
# MD5
python hash_cracker.py 5f4dcc3b5aa765d61d8327deb882cf99 wordlist_sample.txt md5

# SHA-1
python hash_cracker.py 7c4a8d09ca3762af61e59520943dc26494f8941b wordlist_sample.txt sha1
```

## هش‌های نمونه برای تست

| پسورد | MD5 Hash |
|-------|----------|
| password | 5f4dcc3b5aa765d61d8327deb882cf99 |
| admin123 | 0192023a7bbd73250516f069df18b500 |
| 123456 | e10adc3949ba59abbe56e057f20f883e |
| test | 098f6bcd4621d373cade4e832627b4f6 |

## اجرای Demo
```powershell
python demo_presentation.py
```

## راه‌اندازی سریع همه چیز
```powershell
python quick_setup.py
```

## عیب‌یابی

### Django اجرا نمی‌شود؟
```powershell
pip install Django==4.2.7
python manage.py migrate
```

### کاربر وجود ندارد؟
```powershell
python manage.py shell
```
سپس:
```python
from login_app.models import VulnerableUser
VulnerableUser.objects.all()  # لیست کاربران
```

### Port در استفاده است؟
```powershell
# اجرا روی port دیگر
python manage.py runserver 8080
```

