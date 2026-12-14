from django.db import models
from django.contrib.auth.base_user import BaseUserManager
# Create your models here.
class UsreManager(BaseUserManager):
    def create_user(self,phone,password=None, **extra_fields):
        if not phone:
            raise ValueError('phone number is required')
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        user = self.model(phone=phone, **extra_fields)
        user.set_unusable_password(password)    
        user.save(using=self._db)
        return user
    
    def create_superuser(self,username,email=None,password=None, **extra_fields):
        if not username:
            raise ValueError('username is required')
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        if not username:
            raise ValueError('The given username must be set')
        if not email:
            raise ValueError('The given email must be set')
        if not password:
            raise ValueError('The given password must be set')  
        user = self.model(username=username,email=self.normalize_email(email), **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user