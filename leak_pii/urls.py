from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from backend import views

router = routers.DefaultRouter()
router.register('Pessoa', views.PessoaViewSet )

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls')),
    path('testeapp/', include(router.urls)),

]