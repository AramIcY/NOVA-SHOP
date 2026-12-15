from rest_framework import serializers
from accounts.models import User

class requestOTPSerializer(serializers.Serializer):
    phone = serializers.CharField(max_length=15,)
class verifyOTPSerializer(serializers.Serializer):
    phone = serializers.CharField(max_length=15,)
    code = serializers.CharField(max_length=6,)
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'phone_number', 'is_active', 'is_staff']
        read_only_fields= fields