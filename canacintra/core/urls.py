from django.urls import path
from . import views
from core.views import *
from core import views 
from .views import permisos
from .views import roles

app_name = "core"

urlpatterns = [
 path("", views.index, name="index"),
 path("index", views.index, name="index"),
 path('vernoticia', views.vernoticia, name='vernoticia'),  # ← esto debe existir
 path("acerca", views.acerca, name="acerca"),
 path('login/', login.as_view(
        template_name='core/login.html',
        redirect_authenticated_user=True,
        next_page='../index'  # O pon la URL directamente: next_page='/'
    ), name='login'),
path('logout/', views.custom_logout, name='logout'),
path('register/', views.register, name='register'),
path('creapub/', views.creapub, name='creapub'),
path('editpub/', views.listar_publicaciones_para_editar, name='listar_publicaciones_para_editar'),
path('editpub/<int:pk>/', views.editpub, name='editpub'),
path('publicacion/eliminar/<int:pk>/', eliminar_publicacion, name='eliminar_publicacion'),
path('publicacion/elimpub/', elimpub, name='elimpub'),
path('admpub/', views.admpub, name='admpub'),
path('publicacion/aceptar/<int:pk>/', views.aceptar_publicacion, name='aceptar_publicacion'),
path('publicacion/rechazar/<int:pk>/', views.rechazar_publicacion, name='rechazar_publicacion'),
path('publicacion/eliminar/<int:pk>/', views.eliminar_publicacion, name='eliminar_publicacion'),
path('subirfoto/', views.subirfoto, name='subirfoto'),
path("panel", views.panel, name="panel"),
path('perfil/ver/', views.perfil_ver, name='perfil_ver'),
path('perfil/editar/', views.perfil_editar, name='perfil_editar'),
path('perfil/eliminar/', views.perfil_eliminar, name='perfil_eliminar'),  # opcional si eliminas directo
path('perfil/confirmar-eliminar/', views.perfil_confirmar_eliminar, name='perfil_confirmar_eliminar'),
path('mis-publicaciones/', views.mis_publicaciones, name='mis_publicaciones'),
path('usuarios/', views.listuser, name='listuser'),
path('useronl/', views.useronl, name='useronl'),
path('permisos/', permisos, name='permisos'),
path('roles/', roles, name='roles'),
path('all-news/', views.all_news, name='all_news'),
path('search/', views.search, name='search'),
path('comentarios/pendientes/', views.admcomen, name='admcomen'),


 ]
