from django.shortcuts import render
from django.contrib.auth.models import User
from .serializers import UserSerializer
from rest_framework import viewsets
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from rest_framework.permissions import IsAuthenticated,IsAdminUser


# Create your views here.

class UserViewSet(viewsets.ModelViewSet):

    # object-level permission
    # permission_classes = [IsAuthenticated]
    permission_classes = [IsAdminUser]


    queryset = User.objects.all()
    serializer_class = UserSerializer

