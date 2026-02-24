
from rest_framework import serializers

from account.utils import Util
from .models import MyUser
from django.utils.encoding import smart_str,force_bytes, DjangoUnicodeDecodeError
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.contrib.auth.tokens import PasswordResetTokenGenerator
class UserRegistrationSerializer(serializers.ModelSerializer):

    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = MyUser
        fields = ['name', 'email', 'password', 'tc', 'password2']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, attrs):
        password = attrs.get('password')
        password2 = attrs.get('password2')

        if password != password2:
            raise serializers.ValidationError("Passwords do not match")

        return attrs

    def create(self, validated_data):

        email = validated_data.get('email')
        name = validated_data.get('name')
        tc = validated_data.get('tc')
        password = validated_data.get('password')

        user = MyUser.objects.create_user(
            email=email,
            name=name,
            tc=tc,
            password=password
        )

        return user
    
class UserLoginSerializer(serializers.Serializer):
    email = serializers.EmailField(max_length=255)
    password = serializers.CharField()

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
            model = MyUser
            fields = ['id', 'email', 'name']

class UserChangePasswordSerializer(serializers.Serializer):
     password = serializers.CharField(write_only=True)
     password2 = serializers.CharField(write_only=True)
    
     def validate(self, attrs):
          if attrs.get('password') != attrs.get('password2'):
               raise serializers.ValidationError("Passwords do not match")
          return attrs
                           
     def save(self, **kwargs):
         user = self.context.get('request').user
         password = self.validated_data.get('password')
         user.set_password(password)
         user.save()
         return 
     
class SendPasswordResetEmailSerializer(serializers.Serializer):
        email = serializers.EmailField(max_length=255)
        class Meta:
            fields = ['email']
        def validate(self, attrs):
            email = attrs.get('email')
            if MyUser.objects.filter(email=email).exists():
                user = MyUser.objects.get(email=email)
                uid = urlsafe_base64_encode(force_bytes(user.id))
                print('Encoded UID:', uid)
                token = PasswordResetTokenGenerator().make_token(user) 
                print('Generated token:', token) 
                link = 'http://localhost:3000/api/user/reset/'+uid+'/'+token
                print('Password reset link:', link)
                print("generated UID:", uid)  # Debugging statement
                print("Generated token:", token)  # Debugging statement
                # send email
                email_body = f'Click the link to reset your password: {link}'
                data = {
                    'email_subject': 'Password Reset',
                    'email_body': f'Click on the link to reset your password: {link}',
                    'to_email': user.email
                }
                Util.send_email(data)

                return attrs
            else:
                raise serializers.ValidationError("You are not a registered user")

class UserPasswordResetSerializer(serializers.Serializer):
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)
    class Meta:
        fields = ['password', 'password2']

    def validate(self, attrs):
        try:
            password = attrs.get('password')    
            password2 = attrs.get('password2')
            uid = self.context.get('uid')
            token = self.context.get('token')
            if password != password2:
                raise serializers.ValidationError("Passwords do not match")
            id = smart_str(urlsafe_base64_decode(uid))
            user = MyUser.objects.get(id=id)
            if  PasswordResetTokenGenerator().check_token(user, token):
                 user.set_password(attrs['password'])
                 user.save()
            else:
                     raise serializers.ValidationError("Token is not valid or expired")
            print("UID from URL:", uid)
            print("Token from URL:", token)
            print("Decoded user ID:", id)
            return attrs

        except DjangoUnicodeDecodeError as identifier:
            PasswordResetTokenGenerator().check_token(user)
            raise serializers.ValidationError("Token is not valid or expired")