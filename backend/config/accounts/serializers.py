from rest_framework import serializers
from accounts.models import User, UserProfile

class requestOTPSerializer(serializers.Serializer):
    phone = serializers.CharField(max_length=15,)
class verifyOTPSerializer(serializers.Serializer):
    phone = serializers.CharField(max_length=15,)
    code = serializers.CharField(max_length=6,)
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'phone', 'is_active', 'is_staff']
        read_only_fields= fields
class UserProfileSerializer(serializers.ModelSerializer):
    phone=serializers.CharField(source='user.phone', read_only=True)
    class Meta:
        model = UserProfile
        fields = ['id', 'phone', 'first_name', 'last_name', 'gender', 'avatar', 'bio']
        read_only_fields= ['id', 'phone']