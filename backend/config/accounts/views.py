from django.shortcuts import render
from django.contrib.auth import get_user_model
from rest_framework.views import APIView, Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from accounts.serializers import UserProfileSerializer, requestOTPSerializer
from rest_framework.generics import RetrieveUpdateAPIView
from accounts.models import OTP, UserProfile
from accounts.serializers import verifyOTPSerializer
from rest_framework_simplejwt.tokens import RefreshToken
# Create your views here.
User = get_user_model()
class RequestOTPView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = requestOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        phone = serializer.validated_data['phone']
        user, created = User.objects.get_or_create(
            phone=phone,
            defaults={'username': phone, 'is_verified': False},
        )
        if created:
            user.set_unusable_password()
            user.save()
        code = OTP.generate_otp()
        OTP.objects.update_or_create(
            user=user,
            defaults={'code': code, 'is_used': False},
        )
        return Response({'message': 'OTP sent successfully', 'otp': code})


class VerifyOTPView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = verifyOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        phone = serializer.validated_data['phone']
        code = serializer.validated_data['code']
        user = User.objects.filter(phone=phone).first()
        if user is None:
            return Response({'message': 'OTP not found'}, status=404)
        try:
            otp = OTP.objects.get(user=user)
        except OTP.DoesNotExist:
            return Response({'message': 'OTP not found'}, status=404)
        if otp.is_used or otp.is_expired() or otp.code != code:
            return Response({'message': 'Invalid or expired OTP'}, status=400)

        otp.is_used = True
        otp.save()
        user.is_verified = True
        user.save()
        refresh = RefreshToken.for_user(user)
        return Response({
            'message': 'OTP verified successfully',
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        })
class UserProfileView(RetrieveUpdateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = UserProfileSerializer

    def get_object(self):
        profile,created = UserProfile.objects.get_or_create(user=self.request.user)
        return profile