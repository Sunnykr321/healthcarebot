from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
import json, hashlib
from .models import User, Admin, QADataset
from .chatbot import get_response

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register(request):
    if request.method == 'POST':
        full_name = request.POST['full_name']
        email     = request.POST['email']
        password  = hash_password(request.POST['password'])
        phone     = request.POST['phone']
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered!')
        else:
            User.objects.create(full_name=full_name, email=email, password=password, phone=phone)
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
    return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        email    = request.POST['email']
        password = hash_password(request.POST['password'])
        try:
            user = User.objects.get(email=email, password=password)
            request.session['user_id']   = user.id
            request.session['user_name'] = user.full_name
            return redirect('dashboard')
        except User.DoesNotExist:
            messages.error(request, 'Invalid email or password!')
    return render(request, 'login.html')

def logout_view(request):
    request.session.flush()
    return redirect('login')

def dashboard(request):
    if 'user_id' not in request.session:
        return redirect('login')
    return render(request, 'dashboard.html', {'name': request.session['user_name']})

def profile(request):
    if 'user_id' not in request.session:
        return redirect('login')
    user = User.objects.get(id=request.session['user_id'])
    if request.method == 'POST':
        user.full_name = request.POST['full_name']
        user.phone     = request.POST['phone']
        user.address   = request.POST['address']
        user.save()
        messages.success(request, 'Profile updated!')
    return render(request, 'profile.html', {'user': user})

def change_password(request):
    if 'user_id' not in request.session:
        return redirect('login')
    if request.method == 'POST':
        user    = User.objects.get(id=request.session['user_id'])
        old_pass = hash_password(request.POST['old_password'])
        new_pass = hash_password(request.POST['new_password'])
        if user.password == old_pass:
            user.password = new_pass
            user.save()
            messages.success(request, 'Password changed successfully!')
        else:
            messages.error(request, 'Old password is incorrect!')
    return render(request, 'change_password.html')

def chat(request):
    if 'user_id' not in request.session:
        return redirect('login')
    return render(request, 'chat.html')

@csrf_exempt
def get_bot_response(request):
    if request.method == 'POST':
        data     = json.loads(request.body)
        user_msg = data.get('message', '')
        bot_reply = get_response(user_msg)
        return JsonResponse({'reply': bot_reply})

def nearby(request):
    if 'user_id' not in request.session:
        return redirect('login')
    return render(request, 'nearby.html')

def admin_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        try:
            admin = Admin.objects.get(username=username, password=password)
            request.session['admin_id'] = admin.id
            return redirect('admin_dashboard')
        except Admin.DoesNotExist:
            messages.error(request, 'Invalid admin credentials!')
    return render(request, 'admin_login.html')

def admin_logout(request):
    request.session.flush()
    return redirect('admin_login')

def admin_dashboard(request):
    if 'admin_id' not in request.session:
        return redirect('admin_login')
    return render(request, 'admin_dashboard.html', {
        'qa_list': QADataset.objects.all(),
        'users':   User.objects.all()
    })

def manage_qa(request):
    if 'admin_id' not in request.session:
        return redirect('admin_login')
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'add':
            QADataset.objects.create(
                tag=request.POST['tag'], pattern=request.POST['pattern'],
                response=request.POST['response'], keywords=request.POST['keywords'])
        elif action == 'delete':
            QADataset.objects.filter(id=request.POST['qa_id']).delete()
        messages.success(request, 'Done!')
    return redirect('admin_dashboard')

def train_model(request):
    if 'admin_id' not in request.session:
        return redirect('admin_login')
    import subprocess
    subprocess.Popen(['python', 'app/train_model.py'])
    messages.success(request, 'Model training started!')
    return redirect('admin_dashboard')