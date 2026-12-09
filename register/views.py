from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import *
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from rest_framework import status
# Create your views here.


@api_view(['POST'])
def registrsation(request):
    username = request.data.get('username')
    password = request.data.get('password')
    password2 = request.data.get('password2')
    if not username or not password or not password2:
        return Response({'message': "your didnt enter password or username or password2"}, status=status.HTTP_400_BAD_REQUEST)
    if password !=password2:
        return Response({'message': "your passwords are not like"}, status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.filter(username=username).exists()
    if user:
        return Response({'message': "taskoy user uje sushestvuet"}, status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.create_user(username=username, password=password)
    return Response({'message': "registrate successfully"}, status=status.HTTP_200_OK)



@api_view(['POST'])
def login_api_viw(request):
    username = request.data.get('username')
    password = request.data.get('password')
    if not username or not password:
        return Response({"message": "your enter wrong username or paswword"}, status=status.HTTP_400_BAD_REQUEST)
    user = authenticate(request=request, username=username, password=password)
    if not user:
        return Response({"message": "login not found"}, status=status.HTTP_400_BAD_REQUEST)
    login(request, user)
    return Response({"message": "login successfully"}, status=status.HTTP_200_OK)



@api_view(['GET'])
@login_required
def logout_user(request):
    logout(request)
    return Response({'message': 'logout successfully'}, status=status.HTTP_200_OK)

