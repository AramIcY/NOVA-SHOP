from django.db import models
from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractUser 
from django.conf import settings
#from phonenumber_field.modelfields import PhoneNumberField
# Create your models here.
class UserManager(BaseUserManager):
    def create_user(self,phone,password=None, **extra_fields):
        if not phone:
            raise ValueError('phone number is required')
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        user = self.model(phone=phone, **extra_fields)
        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()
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

class User(AbstractUser):

    phone=models.CharField(max_length=15,unique=True,null=True,blank=True)
    is_verified=models.BooleanField(default=False)
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']
    objects = UserManager()
    def __str__(self):
        if self.phone:
            return str(self.phone)
        return self.username or str(self.pk)
class OTP(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name="opt")
    code=models.CharField(max_length=6)
    create_at=models.DateTimeField(auto_now=True)
    is_used=models.BooleanField(default=False)
    def is_expired(self):
        from django.utils import timezone
        expiration_time = self.create_at + timezone.timedelta(minutes=5)
        return timezone.now() > expiration_time

    @staticmethod
    def generate_otp():
        import random
        return str(random.randint(100000, 999999))
    def __str__(self):
        return f"OTP for {self.user.phone} - {self.code}"

class UserProfile(models.Model):
    class Gender(models.TextChoices):
        MALE = "male", "Male"
        FEMALE = "female", "Female"
        OTHER = "other", "Other"
        NOT_SPECIFIED = "not_specified", "Not Specified"
    user=models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )
    first_name=models.CharField(max_length=60,blank=False, verbose_name="First Name")
    last_name=models.CharField(max_length=100,blank=False, verbose_name="Last Name")
    avatar=models.ImageField(upload_to='user/avatars/',blank=True, null= True)
    gender=models.CharField(max_length=20,choices=Gender.choices,default=Gender.NOT_SPECIFIED)
    bio=models.TextField(max_length=500,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name = "profile"
        verbose_name_plural="profiles"