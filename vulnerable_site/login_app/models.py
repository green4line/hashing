from django.db import models
import hashlib
import bcrypt


class VulnerableUser(models.Model):
    """
    مدل کاربر آسیب‌پذیر با هش MD5
    WARNING: این مدل عمدا ناامن طراحی شده برای اهداف آموزشی
    هرگز در محیط واقعی از MD5 برای هش کردن پسورد استفاده نکنید!
    """
    username = models.CharField(max_length=100, unique=True, verbose_name='نام کاربری')
    password_hash = models.CharField(max_length=32, verbose_name='هش پسورد MD5')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    
    class Meta:
        verbose_name = 'کاربر آسیب‌پذیر'
        verbose_name_plural = 'کاربران آسیب‌پذیر'
    
    def __str__(self):
        return f"{self.username} (Hash: {self.password_hash})"
    
    @staticmethod
    def hash_password(password):
        """
        هش کردن پسورد با MD5 (عمدا ناامن!)
        """
        return hashlib.md5(password.encode('utf-8')).hexdigest()
    
    def check_password(self, password):
        """
        بررسی صحت پسورد
        """
        return self.password_hash == self.hash_password(password)
    
    def save(self, *args, **kwargs):
        # اگر password_hash با "plain:" شروع شود، آن را هش می‌کنیم
        if self.password_hash.startswith('plain:'):
            plain_password = self.password_hash[6:]
            self.password_hash = self.hash_password(plain_password)
        super().save(*args, **kwargs)


class SecureUser(models.Model):
    """
    مدل کاربر امن با هش bcrypt
    این روش صحیح و امن برای ذخیره پسورد است
    """
    username = models.CharField(max_length=100, unique=True, verbose_name='نام کاربری')
    password_hash = models.CharField(max_length=60, verbose_name='هش پسورد bcrypt')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    
    class Meta:
        verbose_name = 'کاربر امن'
        verbose_name_plural = 'کاربران امن'
    
    def __str__(self):
        return f"{self.username} (Secure - bcrypt)"
    
    @staticmethod
    def hash_password(password):
        """
        هش کردن پسورد با bcrypt (امن!)
        """
        salt = bcrypt.gensalt(rounds=12)  # 12 rounds = بسیار امن
        return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
    
    def check_password(self, password):
        """
        بررسی صحت پسورد با bcrypt
        """
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash.encode('utf-8'))
    
    def save(self, *args, **kwargs):
        # اگر password_hash با "plain:" شروع شود، آن را هش می‌کنیم
        if self.password_hash.startswith('plain:'):
            plain_password = self.password_hash[6:]
            self.password_hash = self.hash_password(plain_password)
        super().save(*args, **kwargs)
