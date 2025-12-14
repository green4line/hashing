from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import VulnerableUser, SecureUser
import hashlib
import bcrypt
import time
import json


def index(request):
    """
    صفحه اصلی - نمایش لیست کاربران و هش‌های آنها
    """
    users = VulnerableUser.objects.all()
    return render(request, 'index.html', {'users': users})


def secure_panel(request):
    """
    پنل امن - نمایش کاربران با bcrypt
    """
    secure_users = SecureUser.objects.all()
    return render(request, 'secure_panel.html', {'secure_users': secure_users})


def login_view(request):
    """
    صفحه لاگین آسیب‌پذیر
    """
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        
        if username and password:
            try:
                user = VulnerableUser.objects.get(username=username)
                
                # بررسی پسورد با MD5 hash
                if user.check_password(password):
                    messages.success(request, f'✓ خوش آمدید {username}! لاگین موفق')
                    request.session['username'] = username
                    request.session['user_type'] = 'vulnerable'
                    return redirect('dashboard')
                else:
                    messages.error(request, '✗ نام کاربری یا پسورد اشتباه است')
            except VulnerableUser.DoesNotExist:
                messages.error(request, '✗ نام کاربری یا پسورد اشتباه است')
        else:
            messages.error(request, 'لطفا نام کاربری و پسورد را وارد کنید')
    
    return render(request, 'login.html')


def secure_login_view(request):
    """
    صفحه لاگین امن با bcrypt
    """
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        
        if username and password:
            try:
                user = SecureUser.objects.get(username=username)
                
                # بررسی پسورد با bcrypt - کند ولی امن!
                start_time = time.time()
                if user.check_password(password):
                    elapsed = time.time() - start_time
                    messages.success(request, f'✓ خوش آمدید {username}! لاگین امن موفق (زمان: {elapsed:.3f}s)')
                    request.session['username'] = username
                    request.session['user_type'] = 'secure'
                    return redirect('secure_dashboard')
                else:
                    messages.error(request, '✗ نام کاربری یا پسورد اشتباه است')
            except SecureUser.DoesNotExist:
                messages.error(request, '✗ نام کاربری یا پسورد اشتباه است')
        else:
            messages.error(request, 'لطفا نام کاربری و پسورد را وارد کنید')
    
    return render(request, 'secure_login.html')


def dashboard(request):
    """
    صفحه داشبورد بعد از لاگین موفق
    """
    if 'username' not in request.session:
        return redirect('login')
    
    username = request.session['username']
    user = VulnerableUser.objects.get(username=username)
    
    return render(request, 'dashboard.html', {'user': user})


def secure_dashboard(request):
    """
    داشبورد امن
    """
    if 'username' not in request.session or request.session.get('user_type') != 'secure':
        return redirect('secure_login')
    
    username = request.session['username']
    user = SecureUser.objects.get(username=username)
    
    return render(request, 'secure_dashboard.html', {'user': user})


def logout_view(request):
    """
    خروج از سیستم
    """
    if 'username' in request.session:
        del request.session['username']
    if 'user_type' in request.session:
        del request.session['user_type']
    messages.info(request, 'شما از سیستم خارج شدید')
    return redirect('login')


def hash_generator(request):
    """
    ابزار تولید هش برای کاربران
    """
    generated_hash = None
    password_input = None
    bcrypt_hash = None
    bcrypt_time = None
    md5_time = None
    
    if request.method == 'POST':
        password_input = request.POST.get('password', '')
        hash_type = request.POST.get('hash_type', 'md5')
        
        if password_input:
            if hash_type == 'md5':
                start = time.time()
                generated_hash = hashlib.md5(password_input.encode('utf-8')).hexdigest()
                md5_time = time.time() - start
            elif hash_type == 'sha1':
                start = time.time()
                generated_hash = hashlib.sha1(password_input.encode('utf-8')).hexdigest()
                md5_time = time.time() - start
            elif hash_type == 'sha256':
                start = time.time()
                generated_hash = hashlib.sha256(password_input.encode('utf-8')).hexdigest()
                md5_time = time.time() - start
            elif hash_type == 'bcrypt':
                start = time.time()
                salt = bcrypt.gensalt(rounds=12)
                bcrypt_hash = bcrypt.hashpw(password_input.encode('utf-8'), salt).decode('utf-8')
                bcrypt_time = time.time() - start
    
    return render(request, 'hash_generator.html', {
        'generated_hash': generated_hash,
        'password_input': password_input,
        'hash_type': request.POST.get('hash_type', 'md5') if request.method == 'POST' else 'md5',
        'bcrypt_hash': bcrypt_hash,
        'bcrypt_time': bcrypt_time,
        'md5_time': md5_time
    })


def comparison_view(request):
    """
    صفحه مقایسه MD5 vs bcrypt با کرک زنده
    """
    context = {}
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'generate_hashes':
            # تولید هش‌ها
            password = request.POST.get('password', '')
            if password:
                # MD5 Hash
                start = time.time()
                md5_hash = hashlib.md5(password.encode('utf-8')).hexdigest()
                md5_time = time.time() - start
                
                # bcrypt Hash
                start = time.time()
                salt = bcrypt.gensalt(rounds=12)
                bcrypt_hash = bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
                bcrypt_time = time.time() - start
                
                context = {
                    'password': password,
                    'md5_hash': md5_hash,
                    'bcrypt_hash': bcrypt_hash,
                    'md5_gen_time': md5_time,
                    'bcrypt_gen_time': bcrypt_time,
                    'step': 'hashes_generated'
                }
    
    return render(request, 'comparison.html', context)


@csrf_exempt
def crack_hash_live(request):
    """
    API برای کرک زنده هش‌ها
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            hash_value = data.get('hash')
            hash_type = data.get('hash_type')  # 'md5' or 'bcrypt'
            wordlist = data.get('wordlist', [])
            
            if not hash_value or not hash_type or not wordlist:
                return JsonResponse({'error': 'Missing parameters'}, status=400)
            
            results = {
                'found': False,
                'password': None,
                'attempts': 0,
                'time_elapsed': 0,
                'attempts_log': []
            }
            
            start_time = time.time()
            
            for attempt, password in enumerate(wordlist, 1):
                results['attempts'] = attempt
                attempt_start = time.time()
                
                if hash_type == 'md5':
                    # MD5 کرک - سریع
                    test_hash = hashlib.md5(password.encode('utf-8')).hexdigest()
                    match = (test_hash == hash_value)
                    attempt_time = time.time() - attempt_start
                    
                elif hash_type == 'bcrypt':
                    # bcrypt کرک - خیلی کند
                    try:
                        match = bcrypt.checkpw(password.encode('utf-8'), hash_value.encode('utf-8'))
                        attempt_time = time.time() - attempt_start
                    except:
                        match = False
                        attempt_time = time.time() - attempt_start
                
                # لاگ تلاش
                results['attempts_log'].append({
                    'attempt': attempt,
                    'password': password,
                    'match': match,
                    'time': round(attempt_time * 1000, 2)  # میلی‌ثانیه
                })
                
                if match:
                    results['found'] = True
                    results['password'] = password
                    results['time_elapsed'] = time.time() - start_time
                    break
                
                # محدودیت برای جلوگیری از timeout
                if attempt >= 100:
                    break
            
            if not results['found']:
                results['time_elapsed'] = time.time() - start_time
            
            return JsonResponse(results)
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)


def hash_generator_live_view(request):
    """
    صفحه تولید هش زنده با نمایش فرآیند
    """
    return render(request, 'hash_generator_live.html')


def hash_cracking_live_view(request):
    """
    صفحه کرک هش زنده - Reverse Engineering
    """
    return render(request, 'hash_cracking_live.html')


def real_auth_simulation_view(request):
    """
    شبیه‌سازی سیستم واقعی Authentication - تمام لایه‌ها
    """
    return render(request, 'real_auth_simulation.html')


def hash_collision_view(request):
    """
    صفحه نمایش Hash Collision
    """
    collision_data = None
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'find_collision':
            algorithm = request.POST.get('algorithm', 'md5')
            
            if algorithm == 'md5':
                # MD5 Collision شناخته شده
                collision_data = {
                    'algorithm': 'MD5',
                    'file1': {
                        'name': 'file1.bin',
                        'hex': 'd131dd02c5e6eec4693d9a0698aff95c2fcab58712467eab4004583eb8fb7f89',
                        'content_preview': 'Binary data with specific byte sequence...'
                    },
                    'file2': {
                        'name': 'file2.bin', 
                        'hex': 'd131dd02c5e6eec4693d9a0698aff95c2fcab50712467eab4004583eb8fb7f89',
                        'content_preview': 'Different binary data but same hash!'
                    },
                    'hash': 'cee9a457e790cf20d4bdaa6d69f01e41',
                    'type': 'prefix',
                    'year_found': '2004',
                    'researchers': 'Xiaoyun Wang, Dengguo Feng, Xuejia Lai, Hongbo Yu'
                }
            elif algorithm == 'sha1':
                # SHA-1 Collision (SHAttered)
                collision_data = {
                    'algorithm': 'SHA-1',
                    'file1': {
                        'name': 'shattered-1.pdf',
                        'size': '422,435 bytes',
                        'content_preview': 'PDF with specific byte patterns...'
                    },
                    'file2': {
                        'name': 'shattered-2.pdf',
                        'size': '422,435 bytes', 
                        'content_preview': 'Different PDF but same SHA-1 hash!'
                    },
                    'hash': '38762cf7f55934b34d179ae6a4c80cadccbb7f0a',
                    'type': 'chosen-prefix',
                    'year_found': '2017',
                    'researchers': 'Marc Stevens, Elie Bursztein, Pierre Karpman, Ange Albertini, Yarik Markov (Google)',
                    'computation': '9,223,372,036,854,775,808 SHA-1 computations'
                }
    
    return render(request, 'hash_collision.html', {
        'collision_data': collision_data
    })


@csrf_exempt
def generate_collision_demo(request):
    """
    API برای تولید نمونه Hash Collision با Custom Hash Function
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            collision_type = data.get('type', 'simple')
            
            results = {
                'success': True,
                'collisions': []
            }
            
            if collision_type == 'simple':
                # Simple Hash Function با Collision آسان
                # Hash(x) = sum(ord(char)) % 1000
                test_strings = [
                    ('abc', 'cba'),
                    ('hello', 'olleh'),
                    ('test', 'sett'),
                    ('password', 'drowssap'),
                    ('12345', '54321'),
                    ('admin', 'nimda'),
                    ('user', 'resu'),
                    ('demo', 'omed')
                ]
                
                for str1, str2 in test_strings:
                    hash1 = sum(ord(c) for c in str1) % 1000
                    hash2 = sum(ord(c) for c in str2) % 1000
                    
                    if hash1 == hash2:
                        results['collisions'].append({
                            'string1': str1,
                            'string2': str2,
                            'hash': hash1,
                            'algorithm': 'SimpleHash (sum % 1000)'
                        })
            
            elif collision_type == 'birthday':
                # Birthday Attack شبیه‌سازی
                # با Hash Space کوچک (16 bit = 65536)
                import random
                
                hashes = {}
                attempts = 0
                max_attempts = 1000
                
                while len(results['collisions']) < 5 and attempts < max_attempts:
                    # تولید رشته تصادفی
                    random_str = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz0123456789', k=8))
                    
                    # Hash ساده با 16 bit output
                    hash_value = hash(random_str) % 65536
                    
                    if hash_value in hashes:
                        # Collision پیدا شد!
                        results['collisions'].append({
                            'string1': hashes[hash_value],
                            'string2': random_str,
                            'hash': hash_value,
                            'algorithm': '16-bit Hash',
                            'attempts': attempts
                        })
                    else:
                        hashes[hash_value] = random_str
                    
                    attempts += 1
                
                results['total_attempts'] = attempts
                results['hash_space'] = 65536
                results['birthday_paradox'] = True
            
            elif collision_type == 'truncated':
                # Truncated Hash (اول 4 کاراکتر MD5)
                tested = {}
                found = []
                attempts = 0
                
                # افزایش تعداد تلاش‌ها برای یافتن Collision
                # با Hash Space 16^4 = 65536، طبق Birthday Paradox نیاز به ~300 تلاش داریم
                while len(found) < 10 and attempts < 5000:
                    # تولید رشته‌های متنوع‌تر
                    if attempts < 1000:
                        test_input = f"test_{attempts}"
                    elif attempts < 2000:
                        test_input = f"user_{attempts}@mail.com"
                    elif attempts < 3000:
                        test_input = f"pass{attempts}word"
                    elif attempts < 4000:
                        test_input = f"{attempts}_data_string"
                    else:
                        test_input = f"random_{attempts}_value_{attempts*2}"
                    
                    full_hash = hashlib.md5(test_input.encode()).hexdigest()
                    truncated = full_hash[:4]  # فقط 4 کاراکتر اول
                    
                    if truncated in tested:
                        found.append({
                            'string1': tested[truncated],
                            'string2': test_input,
                            'hash': truncated,
                            'full_hash1': hashlib.md5(tested[truncated].encode()).hexdigest(),
                            'full_hash2': full_hash,
                            'algorithm': 'Truncated MD5 (4 chars)',
                            'attempts': attempts
                        })
                    else:
                        tested[truncated] = test_input
                    
                    attempts += 1
                
                results['collisions'] = found
                results['total_attempts'] = attempts
                results['tested_hashes'] = len(tested)
            
            return JsonResponse(results)
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)


