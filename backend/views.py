from django.shortcuts import render
from rest_framework import viewsets, generics

# Create your views here.
from backend.models import Pessoa
from backend.serializers import PessoaSerializer


class PessoaViewSet(viewsets.ModelViewSet):
    #authentication_classes = [SessionAuthentication, BasicAuthentication]
    #permission_classes = [DjangoModelPermissionsOrAnonReadOnly]
    #permission_classes = [permissions.AllowAny]

    queryset = Pessoa.objects.all()
    serializer_class = PessoaSerializer
    http_method_names = ['get', 'post', 'put', 'path','delete']