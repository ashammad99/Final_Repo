
from django.db import models
import re
from datetime import datetime, date
# Create your models here.

class UserManager(models.Manager):
    """Custom manager for User model with validation"""

    def registration_validator(self, data):
        """Validate registration data"""
        errors = {}

        # First Name validation
        first_name = data.get('first_name', '').strip()
        if not first_name:
            errors['first_name'] = 'First name is required'
        elif len(first_name) < 2:
            errors['first_name'] = 'First name must be at least 2 characters'
        elif not first_name.isalpha():
            errors['first_name'] = 'First name should only contain letters'

        # Last Name validation
        last_name = data.get('last_name', '').strip()
        if not last_name:
            errors['last_name'] = 'Last name is required'
        elif len(last_name) < 2:
            errors['last_name'] = 'Last name must be at least 2 characters'
        elif not last_name.isalpha():
            errors['last_name'] = 'Last name should only contain letters'

        # Email validation
        email = data.get('email', '').strip().lower()
        if not email:
            errors['email'] = 'Email is required'
        elif not self.is_valid_email(email):
            errors['email'] = 'Please enter a valid email address'
        else:
            # Check if email already exists (NINJA BONUS)
            if User.objects.filter(email=email).exists():
                errors['email'] = 'An account with this email already exists'


        # Password validation
        password = data.get('password', '')
        if not password:
            errors['password'] = 'Password is required'
        elif len(password) < 8:
            errors['password'] = 'Password must be at least 8 characters'

        # Confirm password validation
        confirm_pw = data.get('confirm_pw', '')
        if not confirm_pw:
            errors['confirm_pw'] = 'Please confirm your password'
        elif password != confirm_pw:
            errors['confirm_pw'] = 'Passwords do not match'

        return errors

    def login_validator(self, data):
        """Validate login data"""
        errors = {}

        email = data.get('email', '').strip().lower()
        password = data.get('password', '')

        if not email:
            errors['email'] = 'Email is required'
        if not password:
            errors['password'] = 'Password is required'

        if not errors:
            # Try to get user
            try:
                user = User.objects.get(email=email)
                # Check password
                if not user.check_password(password):
                    errors['password'] = 'Invalid email or password'
            except User.DoesNotExist:
                errors['email'] = 'Invalid email or password'

        return errors

    @staticmethod
    def is_valid_email(email):
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None


    def create_user(self, data):
        """Create user with validation"""
        errors = self.registration_validator(data)

        if errors:
            return {'success': False, 'errors': errors}

        # Create user
        user = self.create(
            first_name=data.get('first_name', '').strip(),
            last_name=data.get('last_name', '').strip(),
            email=data.get('email', '').strip().lower()
        )

        # Set password (hashed)
        user.set_password(data.get('password'))


        user.save()

        return {'success': True, 'user': user}

class User(models.Model):
    """User model with authentication"""
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)  # Will store hashed password
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)


    objects = UserManager()

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.email})"

    def set_password(self, raw_password):
        """Hash and set password using Django's built-in method"""
        from django.contrib.auth.hashers import make_password
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        """Check if password matches"""
        from django.contrib.auth.hashers import check_password
        return check_password(raw_password, self.password)

    def get_full_name(self):
        """Return user's full name"""
        return f"{self.first_name} {self.last_name}"



class TreeManger(models.Manager):
    def tree_validator(self, postData):
        errors = {}
        species = postData.get('species', '').strip()
        location = postData.get('location', '').strip()
        date_found = postData.get('date_found', '')
        notes = postData.get('notes', '').strip()
        zip_code = postData.get('zip_code', '').strip()

        # all fields are required
        # 1- game name should be at least 2 char
        if len(species) == 0:
            errors['species'] = "species name is required"
        elif len(species) < 2:
            errors['species'] = "species name should be at least 2 characters"

        if len(location) == 0:
            errors['location'] = "location is required"
        elif len(species) < 5:
            errors['location'] = "location  should be at least 5 characters"

        # 2- release date should not be in the future
        if len(date_found) == 0:
            errors['date_found'] = "Release date is required"
        else:
            try:
                rd = date.fromisoformat(date_found)
                if rd > date.today():
                    errors['date_found'] = "Release date should not be in the future"
            except ValueError:
                errors['date_found'] = "Invalid release date"

        if len(notes) == 0:
            errors['notes'] = "Description should not be blank"
        elif len(species) >=  50:
            errors['location'] = "location  should be not exceed 50 characters"

        if len(zip_code) == 0:
            errors['zip_code'] = "zip code is required"
        elif len(zip_code) != 5:
            errors['zip_code'] = "zip code must be equal 5 characters"

        return errors

class Tree(models.Model):
    species = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    date_found = models.DateField()
    zip_code = models.IntegerField()
    notes = models.CharField(max_length=250)
    added_by = models.ForeignKey(User,related_name='added_by',on_delete=models.CASCADE)
    visited_by = models.ManyToManyField(User, related_name="visited_trees")
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = TreeManger()

