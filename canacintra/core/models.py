from django.db import models
from django.contrib.auth.models import User

class Archivo(models.Model):
    id = models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID'),
    nombre = models.CharField(max_length=255)
    nombre_temporal = models.CharField(max_length=255)
    ruta = models.CharField(max_length=255)
    tipo = models.CharField(max_length=100)
    tamano = models.IntegerField(blank=True, null=True)
    descripcion_corta = models.CharField(max_length=150, blank=True, null=True)
    descripcion_larga = models.TextField(blank=True, null=True)
    descargas = models.IntegerField(blank=True, null=True)
    created = models.DateTimeField()
    updated = models.DateTimeField(blank=True, null=True)
    fk_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.nombre  # Muestra el nombre del archivo

    class Meta:
        managed = True
        db_table = 'archivo'

class Categoria(models.Model):
    id = models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID'),
    nombre = models.CharField(max_length=60)
    created = models.DateTimeField()
    updated = models.DateTimeField(blank=True, null=True)
    fk_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.nombre  # Muestra el nombre de la categoría

    class Meta:
        managed = True
        db_table = 'categoria'

class Comentario(models.Model):
    id = models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID'),
    contenido = models.TextField()
    fk_publicacion = models.ForeignKey('Publicacion', models.DO_NOTHING, db_column='fk_publicacion')
    fk_estatu = models.ForeignKey('Estatu', models.DO_NOTHING, db_column='fk_estatu')
    created = models.DateTimeField()
    updated = models.DateTimeField(blank=True, null=True)
    fk_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f'Comentario #{self.pk} - {self.contenido[:30]}...'

    class Meta:
        managed = True
        db_table = 'comentario'

class Estatu(models.Model):
    id = models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID'),
    nombre = models.CharField(max_length=60)
    created = models.DateTimeField()
    updated = models.DateTimeField(blank=True, null=True)
    fk_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.nombre  # Muestra el nombre del estado

    class Meta:
        managed = True
        db_table = 'estatu'

class Fotoportada(models.Model):
    id = models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')
    nombre = models.CharField(max_length=255)
    nombre_temporal = models.CharField(max_length=255)
    ruta = models.CharField(max_length=255)
    tipo = models.CharField(max_length=100)
    tamano = models.IntegerField(blank=True, null=True)
    descripcion_corta = models.CharField(max_length=150, blank=True, null=True)
    descripcion_larga = models.TextField(blank=True, null=True)
    descargas = models.IntegerField(blank=True, null=True)
    creacion = models.DateTimeField()
    actualizacion = models.DateTimeField(blank=True, null=True)
    fk_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    class Meta:
        managed = True
        db_table = 'fotoportada'

class Publicacion(models.Model):
    id = models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')
    titulo = models.CharField(max_length=255)
    resumen = models.CharField(max_length=255, blank=True, null=True)
    contenido = models.TextField(blank=True, null=True)
    fk_foto_portada = models.ForeignKey(Archivo, models.DO_NOTHING, db_column='fk_foto_portada')
    fk_fotoportada = models.ForeignKey(Fotoportada, models.DO_NOTHING, db_column='fk_fotoportada')
    fk_estatu = models.ForeignKey(Estatu, models.DO_NOTHING, db_column='fk_estatu')
    fk_categoria = models.ForeignKey(Categoria, models.DO_NOTHING, db_column='fk_categoria')
    created = models.DateTimeField()
    updated = models.DateTimeField(blank=True, null=True)
    fk_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.titulo  # Muestra el título de la publicación

    class Meta:
        managed = True
        db_table = 'publicacion'

class PublicacionArchivo(models.Model):
    id = models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID'),
    fk_publicacion = models.ForeignKey(Publicacion, models.DO_NOTHING, db_column='fk_publicacion')
    fk_archivo = models.ForeignKey(Archivo, models.DO_NOTHING, db_column='fk_archivo')
    created = models.DateTimeField(blank=True, null=True)
    updated = models.DateTimeField(blank=True, null=True)
    fk_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f'{self.fk_publicacion} - {self.fk_archivo}'

    class Meta:
        managed = True
        db_table = 'publicacion_archivo'
        unique_together = (('id', 'fk_publicacion', 'fk_archivo'),)

