from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import User, Tree
from django.http import JsonResponse
import json
from functools import wraps

def logged_user(request):
    uid = request.session.get('user_id')
    if uid:
        return User.objects.filter(id=uid).first()
    return None

def login_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if 'user_id' not in request.session:
            messages.error(request, "You must be logged in to view this page")
            return redirect('index')

        return view_func(request, *args, **kwargs)

    return wrapper

def index(request):
    """Display login/registration page"""
    if 'user_id' in request.session:
        return redirect('dashboard')
    return render(request, 'index.html')


def register(request):
    """Handle user registration"""
    if request.method == 'POST':
        data = {
            'first_name': request.POST.get('first_name', ''),
            'last_name': request.POST.get('last_name', ''),
            'email': request.POST.get('email', ''),
            'password': request.POST.get('password', ''),
            'confirm_pw': request.POST.get('confirm_pw', ''),
            'birthday': request.POST.get('birthday', ''),
        }

        result = User.objects.create_user(data)

        if result['success']:
            user = result['user']
            request.session['user_id'] = user.id
            request.session['user_name'] = user.get_full_name()
            messages.success(request, f'Successfully registered!')
            return redirect('dashboard')
        else:
            for field, error in result['errors'].items():
                messages.error(request, error)
            return render(request, 'index.html', {
                'old_data': data,
                'errors': result['errors']
            })

    return redirect('index')


def login(request):
    """Handle user login"""
    if request.method == 'POST':
        data = {
            'email': request.POST.get('email', ''),
            'password': request.POST.get('password', '')
        }

        errors = User.objects.login_validator(data)

        if errors:
            for field, error in errors.items():
                messages.error(request, error)
            return render(request, 'index.html', {
                'login_errors': errors,
                'login_data': data
            })

        user = User.objects.get(email=data['email'])
        request.session['user_id'] = user.id
        request.session['user_name'] = user.get_full_name()
        messages.success(request, f'Successfully logged in!')
        return redirect('dashboard')

    return redirect('index')

@login_required
def dashboard(request):
    """Display success page (session protected)"""
    try:
        user = User.objects.get(id=request.session['user_id'])

    except User.DoesNotExist:
        request.session.flush()
        return redirect('index')

    context = {
        'user': user,
        'user_name': request.session.get('user_name', ''),
        'trees': Tree.objects.all()
    }
    return render(request, 'dashboard.html', context)


def logout(request):
    """Handle user logout"""
    request.session.flush()
    messages.success(request, 'Successfully logged out!')
    return redirect('index')


def check_email_ajax(request):
    """Check if email is unique via AJAX"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            email = data.get('email', '').strip().lower()

            if not email:
                return JsonResponse({'available': False, 'message': 'Email is required'})

            if User.objects.filter(email=email).exists():
                return JsonResponse({'available': False, 'message': 'Email already in use'})
            else:
                return JsonResponse({'available': True, 'message': 'Email is available'})
        except:
            return JsonResponse({'error': 'Invalid request'})

    return JsonResponse({'error': 'Method not allowed'})



def create_tree(request):
    if request.method == 'POST':
        errors = Tree.objects.tree_validator(request.POST)
        user = logged_user(request)
        if errors:
            for value in errors.values():
                messages.error(request, value, extra_tags='tree')
            return redirect('create_tree')
        Tree.objects.create(
            species=request.POST['species'].strip(),
            location=request.POST['location'].strip(),
            date_found=request.POST['date_found'],
            notes=request.POST['notes'].strip(),
            added_by=user,
            zip_code=request.POST['zip_code'].strip(),
        )
        return redirect('/dashboard')
    return render(request,'create_tree.html')

@login_required
def update_tree(request, tree_id):
    user = logged_user(request)
    if request.method == "POST":

        errors = Tree.objects.tree_validator(request.POST)

        if errors:
            for value in errors.values():
                messages.error(request, value, extra_tags='tree')
            return redirect('edit_tree', tree_id=tree_id)
        try:
            tree = Tree.objects.get(id=tree_id)


        except Tree.DoesNotExist:
            return redirect('dashboard')
        # Apply the changes
        tree.species = request.POST['species'].strip(),
        tree.notes = request.POST['notes'].strip(),
        tree.location = request.POST['location'].strip(),
        tree. date_found=request.POST['date_found'],
        tree.zip_code = request.POST['zip_code'].strip(),
        tree.save()

    return redirect('edit_tree')

def edit_tree(request,tree_id):
    user = logged_user(request)
    tree = Tree.objects.get(id=tree_id)

    context = {
        'user': user,
        'tree': tree
    }
    if tree.added_by == user:
        return render(request, 'edit_tree.html', context=context)

    return redirect('dashboard')


@login_required
def delete_tree(request,tree_id):
    user = logged_user(request)
    tree = Tree.objects.get(id=tree_id)
    if tree.added_by == user:
        tree.delete()
    else:
        messages.error(request, "You can only delete tree you uploaded", extra_tags='tree')
    return redirect('dashboard')


def tree_info(request,tree_id):
    user = logged_user(request)
    tree = Tree.objects.get(id=tree_id)
    context = {
        'tree': tree,
        'user': user,
    }
    return render(request, 'tree_info.html', context=context)

@login_required
def visit_tree(request,tree_id):
    user = logged_user(request)
    tree = Tree.objects.get(id=tree_id)
    tree.visited_by.add(user)
    return redirect('tree_info', tree_id=tree_id)

def trees_by_zip_code(request,zip_code):
    if zip_code:
        trees = Tree.objects.filter(zip_code=zip_code)
        context = {
            'trees': trees
        }
        return render(request, "trees_by_zip_code.html", context=context)
    return redirect('dashboard')