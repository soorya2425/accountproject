from django.contrib.auth.models import User
from django.contrib.auth import authenticate

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.authtoken.models import Token


# -------------------- SIGNUP API --------------------
@api_view(['POST'])
def signup(request):

    username = request.data.get('name')
    password1 = request.data.get('password1')
    password2 = request.data.get('password2')

    # Check empty fields
    if not username or not password1 or not password2:
        return Response({
            "message": "All fields are required"
        })

    # Check passwords match
    if password1 != password2:
        return Response({
            "message": "Passwords do not match"
        })

    # Check user already exists
    if User.objects.filter(username=username).exists():
        return Response({
            "message": "User already exists"
        })

    # Create new user
    user = User.objects.create_user(
        username=username,
        password=password1
    )

    return Response({
        "message": "Account Created Successfully"
    })


# -------------------- LOGIN API --------------------
@api_view(['POST'])
def login(request):

    username = request.data.get('name')
    password = request.data.get('password')

    # Check empty fields
    if not username or not password:
        return Response({
            "message": "Username and Password are required"
        })

    # Authenticate user
    user = authenticate(
        username=username,
        password=password
    )

    if user is not None:

        # Generate token
        token, created = Token.objects.get_or_create(user=user)

        return Response({
            "name": user.username,
            "token": token.key
        })

    return Response({
        "message": "Invalid Username or Password"
    })