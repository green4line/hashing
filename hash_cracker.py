#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Hash Cracker - Dictionary Attack Tool
Educational project for demonstrating hashing concepts
WARNING: For educational purposes only! Use responsibly.
"""

import hashlib
import sys
import time
from typing import Optional, Tuple


class HashCracker:
    """
    کلاس کراکر هش برای حمله دیکشنری به MD5 و SHA-1
    """
    
    SUPPORTED_ALGORITHMS = ['md5', 'sha1', 'sha256']
    
    def __init__(self, hash_type: str = 'md5'):
        """
        سازنده کلاس
        
        Args:
            hash_type: نوع الگوریتم هش (md5, sha1, sha256)
        """
        if hash_type.lower() not in self.SUPPORTED_ALGORITHMS:
            raise ValueError(f"الگوریتم پشتیبانی نشده. استفاده کنید از: {', '.join(self.SUPPORTED_ALGORITHMS)}")
        
        self.hash_type = hash_type.lower()
        self.attempts = 0
        self.start_time = None
    
    def hash_password(self, password: str) -> str:
        """
        هش کردن پسورد با الگوریتم انتخابی
        
        Args:
            password: رشته پسورد
            
        Returns:
            هش شده پسورد به صورت hexadecimal
        """
        if self.hash_type == 'md5':
            return hashlib.md5(password.encode('utf-8')).hexdigest()
        elif self.hash_type == 'sha1':
            return hashlib.sha1(password.encode('utf-8')).hexdigest()
        elif self.hash_type == 'sha256':
            return hashlib.sha256(password.encode('utf-8')).hexdigest()
    
    def crack(self, target_hash: str, wordlist_path: str, verbose: bool = True) -> Optional[Tuple[str, int, float]]:
        """
        کراک کردن هش با استفاده از حمله دیکشنری
        
        Args:
            target_hash: هش هدف که باید کراک شود
            wordlist_path: مسیر فایل wordlist
            verbose: نمایش پیشرفت
            
        Returns:
            Tuple از (پسورد یافت شده، تعداد تلاش‌ها، زمان صرف شده) یا None
        """
        self.attempts = 0
        self.start_time = time.time()
        target_hash = target_hash.lower().strip()
        
        if verbose:
            print(f"[*] شروع حمله دیکشنری...")
            print(f"[*] الگوریتم: {self.hash_type.upper()}")
            print(f"[*] هش هدف: {target_hash}")
            print(f"[*] Wordlist: {wordlist_path}\n")
        
        try:
            with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as wordlist:
                for line in wordlist:
                    password = line.strip()
                    if not password:
                        continue
                    
                    self.attempts += 1
                    hash_attempt = self.hash_password(password)
                    
                    # نمایش پیشرفت هر 10000 تلاش
                    if verbose and self.attempts % 10000 == 0:
                        elapsed = time.time() - self.start_time
                        rate = self.attempts / elapsed if elapsed > 0 else 0
                        print(f"[~] تلاش: {self.attempts:,} | سرعت: {rate:,.0f} hash/s", end='\r')
                    
                    if hash_attempt == target_hash:
                        elapsed_time = time.time() - self.start_time
                        if verbose:
                            print(f"\n\n{'='*60}")
                            print(f"[+] ✓ هش کراک شد!")
                            print(f"[+] پسورد: {password}")
                            print(f"[+] تعداد تلاش‌ها: {self.attempts:,}")
                            print(f"[+] زمان صرف شده: {elapsed_time:.2f} ثانیه")
                            print(f"[+] سرعت میانگین: {self.attempts/elapsed_time:,.0f} hash/s")
                            print(f"{'='*60}")
                        
                        return (password, self.attempts, elapsed_time)
            
            # اگر پسورد پیدا نشد
            elapsed_time = time.time() - self.start_time
            if verbose:
                print(f"\n\n[-] هش کراک نشد!")
                print(f"[-] تعداد کل تلاش‌ها: {self.attempts:,}")
                print(f"[-] زمان صرف شده: {elapsed_time:.2f} ثانیه")
            
            return None
            
        except FileNotFoundError:
            print(f"[!] خطا: فایل wordlist پیدا نشد: {wordlist_path}")
            return None
        except Exception as e:
            print(f"[!] خطا: {str(e)}")
            return None


def generate_hash(password: str, hash_type: str = 'md5') -> str:
    """
    تابع کمکی برای تولید هش از یک پسورد
    
    Args:
        password: پسورد
        hash_type: نوع الگوریتم
        
    Returns:
        هش تولید شده
    """
    cracker = HashCracker(hash_type)
    return cracker.hash_password(password)


def main():
    """
    تابع اصلی برای اجرای اسکریپت از command line
    """
    print("""
    ╔═══════════════════════════════════════════════════════╗
    ║         Hash Cracker - Dictionary Attack             ║
    ║              Educational Tool 🎓                      ║
    ║         For Academic Purposes Only!                   ║
    ╚═══════════════════════════════════════════════════════╝
    """)
    
    if len(sys.argv) < 2:
        print("استفاده:")
        print(f"  {sys.argv[0]} <hash> <wordlist> [algorithm]")
        print(f"\nتولید هش:")
        print(f"  {sys.argv[0]} --generate <password> [algorithm]")
        print(f"\nمثال:")
        print(f"  {sys.argv[0]} 5f4dcc3b5aa765d61d8327deb882cf99 rockyou.txt md5")
        print(f"  {sys.argv[0]} --generate mypassword md5")
        print(f"\nالگوریتم‌های پشتیبانی شده: {', '.join(HashCracker.SUPPORTED_ALGORITHMS)}")
        sys.exit(1)
    
    # حالت تولید هش
    if sys.argv[1] == '--generate':
        if len(sys.argv) < 3:
            print("[!] لطفا پسورد را وارد کنید")
            sys.exit(1)
        
        password = sys.argv[2]
        hash_type = sys.argv[3] if len(sys.argv) > 3 else 'md5'
        
        try:
            hash_value = generate_hash(password, hash_type)
            print(f"\n[+] پسورد: {password}")
            print(f"[+] {hash_type.upper()} Hash: {hash_value}\n")
        except ValueError as e:
            print(f"[!] خطا: {e}")
        
        sys.exit(0)
    
    # حالت کراک هش
    if len(sys.argv) < 3:
        print("[!] لطفا هش و wordlist را وارد کنید")
        sys.exit(1)
    
    target_hash = sys.argv[1]
    wordlist_path = sys.argv[2]
    hash_type = sys.argv[3] if len(sys.argv) > 3 else 'md5'
    
    try:
        cracker = HashCracker(hash_type)
        result = cracker.crack(target_hash, wordlist_path)
        
        if result:
            sys.exit(0)  # موفق
        else:
            sys.exit(1)  # ناموفق
            
    except ValueError as e:
        print(f"[!] خطا: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n[!] متوقف شد توسط کاربر")
        sys.exit(130)


if __name__ == "__main__":
    main()
