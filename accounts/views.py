from django.contrib.auth.models import User
from django.contrib.auth import authenticate

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.authtoken.models import Token


@api_view(['POST'])
def signup(request):

    username = request.data.get('name')
    password = request.data.get('password')

    if User.objects.filter(username=username).exists():
        return Response({"message": "User already exists"})

    user = User.objects.create_user(
        username=username,
        password=password
    )

    return Response({
        "message": "Account Created Successfully"
    })


@api_view(['POST'])
def login(request):

    username = request.data.get('name')
    password = request.data.get('password')

    user = authenticate(
        username=username,
        password=password
    )

    if user is not None:

        token, created = Token.objects.get_or_create(user=user)

        return Response({
            "name": user.username,
            "token": token.key
        })

    return Response({
        "message": "Invalid Username or Password"
    })