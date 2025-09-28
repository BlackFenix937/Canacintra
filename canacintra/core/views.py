import os
import mimetypes
from django.conf import settings
from django.utils import timezone
from django.utils.timezone import now
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import logout, update_session_auth_hash
from django.contrib.auth.views import LoginView
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User, Group, Permission
from django.contrib.sessions.models import Session
from django.urls import reverse
from django.views.decorators.http import require_http_methods
from django.db.models import Q
# Formularios
from templates.core.forms import CustomLoginForm, CustomRegisterForm, PublicacionForm, UserForm
# Modelos propios
from .models import Archivo, Publicacion, Estatu, Categoria, Comentario, Fotoportada

# Create your views here.

def index(request):
    categoria_id = request.GET.get('categoria')
    aceptada = Estatu.objects.get(nombre='aceptada')
    categorias = Categoria.objects.all()
    publicaciones_por_categoria = {}
    publicaciones_filtradas = None  # Para cuando se filtra por categoría
    categoria_filtrada = None

    if categoria_id:
        # Filtrado por categoría seleccionada
        categoria_filtrada = get_object_or_404(Categoria, pk=categoria_id)
        publicaciones = Publicacion.objects.filter(
            fk_estatu=aceptada,
            fk_categoria=categoria_filtrada
        ).select_related('fk_user', 'fk_foto_portada', 'fk_estatu', 'fk_categoria').order_by('-created')

        publicaciones_filtradas = publicaciones

        publicaciones_recientes = Publicacion.objects.filter(
        fk_estatu=aceptada
        ).order_by('-created')[:5]  # Últimas 5 publicaciones
    else:
        # Agrupar todas las publicaciones aceptadas por categoría
        for categoria in categorias:
            publicaciones = Publicacion.objects.filter(
                fk_estatu=aceptada,
                fk_categoria=categoria
            ).select_related('fk_user', 'fk_foto_portada', 'fk_estatu', 'fk_categoria').order_by('-created')
            if publicaciones.exists():
                publicaciones_por_categoria[categoria] = publicaciones

    return render(request, 'core/index.html', {
        'categorias': categorias,
        'publicaciones_por_categoria': publicaciones_por_categoria,
        'categoria_filtrada': categoria_filtrada,
        'publicaciones_filtradas': publicaciones_filtradas,
        
    })

def vernoticia(request):
    id_noticia = request.GET.get('id')
    if not id_noticia or not id_noticia.isdigit():
        return render(request, 'core/error.html', {'mensaje': 'ID no válido'})
    
    noticia = get_object_or_404(Publicacion, pk=int(id_noticia))

    # Procesar formulario de comentario
    if request.method == 'POST':
        contenido = request.POST.get('contenido')
        if contenido and request.user.is_authenticated:
            Comentario.objects.create(
                contenido=contenido,
                fk_publicacion=noticia,
                fk_estatu_id=3,  # Estado "pendiente"
                created=timezone.now(),
                fk_user=request.user
            )
            return redirect(f"{request.path}?id={id_noticia}")

    # Filtrar solo comentarios aceptados (estado = 1)
    comentarios_aceptados = noticia.comentario_set.filter(fk_estatu_id=1).select_related('fk_user').order_by('-created')

    context = {
        'publicacion': noticia,
        'comentarios': comentarios_aceptados
    }
    return render(request, 'core/vernoticia.html', context)

def acerca(request):
    return render(request,'core/acerca.html')

class login(LoginView):
    template_name = 'core/login.html'
    authentication_form = CustomLoginForm

def custom_logout(request):
    logout(request)
    messages.success(request, "Sesión cerrada con éxito.")
    return redirect('../index')  

def home(request):
    publicaciones = Publicacion.objects.select_related('fk_user', 'fk_foto_portada', 'fk_estatu').order_by('-created')[:9]
    return render(request, 'index.html', {'publicacion': publicaciones})

def register(request):
    if request.method == 'POST':
        form = CustomRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Registro exitoso. Ya puedes iniciar sesión.")
            return redirect('core:login')
    else:
        form = CustomRegisterForm()
    return render(request, 'core/register.html', {'form': form})

@login_required
@user_passes_test(lambda u: u.is_staff)
def creapub(request):
    if request.method == 'POST':
        form = PublicacionForm(request.POST, request.FILES)
        if form.is_valid():
            publicacion = form.save(commit=False)
            publicacion.fk_estatu = Estatu.objects.get(pk=3)
            publicacion.fk_user = request.user
            publicacion.created = timezone.now()
            publicacion.updated = timezone.now()

            imagen = request.FILES.get('nueva_foto_portada')
            if imagen:
                # Directorio donde se guardan las imágenes
                ruta = os.path.join(settings.BASE_DIR, 'static', 'images')
                os.makedirs(ruta, exist_ok=True)
                archivo_path = os.path.join(ruta, imagen.name)

                # Guardar archivo físicamente
                with open(archivo_path, 'wb+') as destino:
                    for chunk in imagen.chunks():
                        destino.write(chunk)

                # Obtener tipo MIME
                tipo, _ = mimetypes.guess_type(imagen.name)

                # Crear registro en Fotoportada
                foto = Fotoportada.objects.create(
                    nombre=imagen.name,
                    nombre_temporal=imagen.name,
                    ruta='images',  # Solo la carpeta relativa dentro de static
                    tipo=tipo or imagen.content_type or 'application/octet-stream',
                    tamano=imagen.size,
                    creacion=timezone.now(),
                    fk_user=request.user
                )
                publicacion.fk_fotoportada = foto

            publicacion.save()
            messages.success(request, "Publicación creada correctamente.")
            return redirect('core:index')
        else:
            messages.error(request, "Por favor corrige los errores en el formulario.")
    else:
        form = PublicacionForm()

    return render(request, 'core/creapub.html', {'form': form})

def editpub(request, pk):
    publicacion = get_object_or_404(Publicacion, pk=pk)

    if request.method == 'POST':
        form = PublicacionForm(request.POST, request.FILES, instance=publicacion)
        if form.is_valid():
            form.save()
            url = reverse('vernoticia')
            return redirect(f'{url}?id={publicacion.pk}')
    else:
        form = PublicacionForm(instance=publicacion)

    context = {'form': form}
    return render(request, 'core/editpub.html', context)

@login_required
@user_passes_test(lambda u: u.is_staff)
def listar_publicaciones_para_editar(request):
    publicaciones = Publicacion.objects.all().order_by('-created')
    return render(request, 'core/listar_publicaciones_para_editar.html', {'publicaciones': publicaciones})

@login_required
@user_passes_test(lambda u: u.is_staff)
def editpub(request, pk):
    publicacion = get_object_or_404(Publicacion, pk=pk)

    if request.method == 'POST':
        form = PublicacionForm(request.POST, request.FILES, instance=publicacion)
        if form.is_valid():
            form.save()
            # Redirigir a la página para ver la noticia después de editar
            url = reverse('core:vernoticia')
            return redirect(f'{url}?id={publicacion.pk}')
    else:
        form = PublicacionForm(instance=publicacion)

    return render(request, 'core/editpub.html', {'form': form})

@login_required
@user_passes_test(lambda u: u.is_staff)
def elimpub(request):
    if request.method == 'POST':
        pub_id = request.POST.get('pub_id')
        publicacion = get_object_or_404(Publicacion, id=pub_id)
        
        # Borrar comentarios relacionados antes de eliminar la publicación
        publicacion.comentario_set.all().delete()
        
        # Eliminar la publicación
        publicacion.delete()
        
        # Opcional: mensaje de éxito o redirigir a la misma página
        return redirect('core:elimpub')  # Ajusta según tu URL name

    # Si es GET, mostrar la lista de publicaciones
    publicaciones = Publicacion.objects.all().order_by('-created')
    return render(request, 'core/elimpub.html', {'publicaciones': publicaciones})

@login_required
@user_passes_test(lambda u: u.is_staff)
def eliminar_publicacion(request, pk):
    if request.method == 'POST':
        publicacion = get_object_or_404(Publicacion, pk=pk)
        # Eliminar comentarios relacionados
        publicacion.comentario_set.all().delete()
        # Eliminar archivos relacionados
        publicacion.publicacionarchivo_set.all().delete()
        # Eliminar la publicación
        publicacion.delete()
        return redirect('core:elimpub')
    return redirect('core:elimpub')

@login_required
@user_passes_test(lambda u: u.is_staff)
def admpub(request):
    aceptada = Estatu.objects.get(nombre='aceptada')
    pendiente = Estatu.objects.get(nombre='pendiente')
    rechazada = Estatu.objects.get(nombre='rechazada')

    publicaciones_aceptadas = Publicacion.objects.filter(fk_estatu=aceptada).order_by('-created')
    publicaciones_pendientes = Publicacion.objects.filter(fk_estatu=pendiente).order_by('-created')
    publicaciones_rechazadas = Publicacion.objects.filter(fk_estatu=rechazada).order_by('-created')

    context = {
        'aceptadas': publicaciones_aceptadas,
        'pendientes': publicaciones_pendientes,
        'rechazadas': publicaciones_rechazadas,
    }
    return render(request, 'core/admpub.html', context)

@login_required
@user_passes_test(lambda u: u.is_staff)
def aceptar_publicacion(request, pk):
    publicacion = get_object_or_404(Publicacion, pk=pk)
    publicacion.fk_estatu = Estatu.objects.get(nombre='aceptada')
    publicacion.save()
    return redirect('core:admpub')

@login_required
@user_passes_test(lambda u: u.is_staff)
def rechazar_publicacion(request, pk):
    publicacion = get_object_or_404(Publicacion, pk=pk)
    publicacion.fk_estatu = Estatu.objects.get(nombre='rechazada')
    publicacion.save()
    return redirect('core:admpub')


@login_required
@user_passes_test(lambda u: u.is_staff)
def subirfoto(request):
    if request.method == 'POST':
        uploaded_file = request.FILES.get('foto')
        if uploaded_file:
            images_dir = os.path.join(settings.BASE_DIR, 'static', 'images')
            os.makedirs(images_dir, exist_ok=True)

            file_path = os.path.join(images_dir, uploaded_file.name)

            # Guardar archivo físico
            with open(file_path, 'wb+') as destination:
                for chunk in uploaded_file.chunks():
                    destination.write(chunk)

            # Obtener tipo mime
            tipo, _ = mimetypes.guess_type(uploaded_file.name)

            # Crear objeto Archivo
            archivo = Archivo(
                nombre=uploaded_file.name,
                nombre_temporal=uploaded_file.name,  # Puedes usar otro nombre si tienes lógica para nombre temporal
                ruta=f'images/{uploaded_file.name}',  # Ruta relativa dentro de static
                tipo=tipo or 'application/octet-stream',
                tamano=uploaded_file.size,
                descripcion_corta='Foto subida desde formulario',
                descripcion_larga='',
                descargas=0,
                created=timezone.now(),
                updated=timezone.now(),
                fk_user=request.user
            )
            archivo.save()

            messages.success(request, f"Foto '{uploaded_file.name}' subida correctamente y guardada en la base de datos.")
            return redirect('core:subirfoto')

        else:
            messages.error(request, "No se ha seleccionado ninguna foto.")
    
    return render(request, 'core/subirfoto.html')

def panel(request):
    return render(request,'core/panel.html')

@login_required
def perfil_ver(request):
    return render(request, 'core/perfil.html', {'user': request.user})

# Vista para editar el perfil
@login_required
def perfil_editar(request):
    user = request.user

    if request.method == 'POST':
        user_form = UserForm(request.POST, instance=user)
        password_form = PasswordChangeForm(user, request.POST)

        if user_form.is_valid() and password_form.is_valid():
            user_form.save()
            password_form.save()
            update_session_auth_hash(request, user)  # para no cerrar sesión después de cambiar la contraseña
            return redirect('core:perfil_ver')
    else:
        user_form = UserForm(instance=user)
        password_form = PasswordChangeForm(user)

    return render(request, 'core/perfil_editar.html', {
        'form': user_form,
        'password_form': password_form,
    })
# Vista para mostrar la confirmación de eliminación
@login_required
def perfil_confirmar_eliminar(request):
    if request.method == 'POST':
        user = request.user
        logout(request)
        user.delete()
        messages.success(request, 'Tu perfil ha sido eliminado correctamente.')
        return redirect('home')  # Cambiar 'home' por tu URL de inicio
    return render(request, 'core/perfil_confirmar_eliminar.html')

# Vista directa de eliminación (opcional)
@login_required
def perfil_eliminar(request):
    user = request.user
    logout(request)
    user.delete()
    messages.success(request, 'Tu perfil ha sido eliminado.')
    return redirect('home')

def mis_publicaciones(request):
    user = request.user
    publicaciones = Publicacion.objects.filter(fk_user=user).order_by('-created')
    
    publicacion_id = request.GET.get('id')
    publicacion = None
    if publicacion_id:
        publicacion = get_object_or_404(Publicacion, id=publicacion_id, fk_user=user)
    
    context = {
        'publicaciones': publicaciones,
        'publicacion': publicacion,
    }
    return render(request, 'core/mis_publicaciones.html', context)

def listuser(request):
    users = User.objects.all()
    return render(request, 'core/listusers.html', {'users': users})

def usuarios_activos():
    sesiones = Session.objects.filter(expire_date__gte=now())
    user_ids = []

    for sesion in sesiones:
        data = sesion.get_decoded()
        user_id = data.get('_auth_user_id')
        if user_id:
            user_ids.append(user_id)

    usuarios = User.objects.filter(id__in=user_ids).distinct()
    return usuarios

def useronl(request):
    usuarios = usuarios_activos()
    return render(request, 'core/useronl.html', {'usuarios': usuarios})

def permisos(request):
    permisos = Permission.objects.all().order_by('content_type__app_label', 'codename')
    
    # Obtener usuarios con permisos individuales
    usuarios = User.objects.prefetch_related('user_permissions').all()
    
    return render(request, 'core/permisos.html', {
        'permisos': permisos,
        'usuarios': usuarios,
    })

def roles(request):
    grupos = Group.objects.prefetch_related('permissions', 'user_set').all()
    return render(request, 'core/roles.html', {
        'grupos': grupos,
    })

def all_news(request):
    aceptada = Estatu.objects.get(nombre='aceptada')
    
    publicaciones = Publicacion.objects.select_related(
        'fk_user', 'fk_foto_portada', 'fk_estatu', 'fk_categoria'
    ).filter(fk_estatu=aceptada).order_by('-created')
    
    return render(request, 'core/all_news.html', {
        'publicaciones': publicaciones
    })


def search(request):
    query = request.GET.get('q', '').strip()
    resultados = []

    if query:
        resultados = Publicacion.objects.filter(
            Q(titulo__icontains=query) |
            Q(resumen__icontains=query) |
            Q(contenido__icontains=query)
        ).order_by('-created')

    context = {
        'query': query,
        'resultados': resultados,
    }
    return render(request, 'core/search.html', context)

@login_required
@require_http_methods(["GET", "POST"])
def admcomen(request):
    pendiente = Estatu.objects.get(nombre='pendiente')
    aceptada = Estatu.objects.get(nombre='aceptada')
    rechazada = Estatu.objects.get(nombre='rechazada')

    if request.method == 'POST':
        comentario_id = request.POST.get('comentario_id')
        accion = request.POST.get('accion')
        comentario = get_object_or_404(Comentario, pk=comentario_id)

        if accion == 'aceptar':
            comentario.fk_estatu = aceptada
        elif accion == 'rechazar':
            comentario.fk_estatu = rechazada
        elif accion == 'eliminar':
            comentario.delete()
            return redirect('core:admcomen')  # Reemplaza con el nombre real de la URL

        comentario.save()
        return redirect('core:admcomen')

    context = {
        'comentarios_pendientes': Comentario.objects.filter(fk_estatu=pendiente).select_related('fk_user'),
        'comentarios_aceptados': Comentario.objects.filter(fk_estatu=aceptada).select_related('fk_user'),
        'comentarios_rechazados': Comentario.objects.filter(fk_estatu=rechazada).select_related('fk_user'),
    }
    return render(request, 'core/admcomen.html', context)