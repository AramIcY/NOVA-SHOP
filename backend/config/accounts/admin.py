from django.contrib import admin

from .models import OTP, User, UserProfile

class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "first_name", "last_name", "gender")

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'phone', 'email', 'is_verified', 'is_staff')
    search_fields = ('username', 'phone', 'email')


@admin.register(OTP)
class OTPAdmin(admin.ModelAdmin):
    list_display = ('user', 'code', 'create_at', 'is_used')
    readonly_fields = ('create_at',)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'first_name', 'last_name', 'gender')