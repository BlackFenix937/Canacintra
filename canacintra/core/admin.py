from django.contrib import admin
from .models import Categoria
from .models import Archivo
from .models import Comentario
from .models import Estatu
from .models import Publicacion
from .models import PublicacionArchivo
from .models import Fotoportada

class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre', 'created', 'updated', 'fk_user']

class ArchivoAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre', 'nombre_temporal', 'ruta', 'tipo', 'tamano', 'descripcion_corta', 'descripcion_larga', 'descargas', 'created', 'updated', 'fk_user']

class EstatuAdmin(admin.ModelAdmin):
    list_display =['id', 'nombre', 'created', 'updated', 'fk_user']
    
class ComentarioAdmin(admin.ModelAdmin):
    list_display =['id', 'contenido', 'fk_publicacion', 'fk_estatu', 'created', 'updated', 'fk_user']

class PublicacionAdmin(admin.ModelAdmin):
    list_display =['id', 'titulo', 'resumen', 'contenido', 'fk_foto_portada', 'fk_estatu', 'fk_categoria', 'created', 'updated', 'fk_user', 'fk_fotoportada']

class PublicacionArchivoAdmin(admin.ModelAdmin):
    list_display = ['id', 'fk_publicacion', 'fk_archivo', 'created', 'updated', 'fk_user']

class FotoPortadaAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre', 'nombre_temporal', 'ruta', 'tipo', 'tamano', 'descripcion_corta', 'descripcion_larga', 'descargas', 'creacion', 'actualizacion', 'fk_user']

admin.site.register(Categoria, CategoriaAdmin)
admin.site.register(Archivo, ArchivoAdmin)
admin.site.register(Comentario, ComentarioAdmin)
admin.site.register(Estatu, EstatuAdmin)
admin.site.register(Publicacion, PublicacionAdmin)
admin.site.register(PublicacionArchivo, PublicacionArchivoAdmin)
admin.site.register(Fotoportada, FotoPortadaAdmin)