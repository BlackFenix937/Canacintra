# Canacintra Blog

Plataforma web desarrollada con Django para la gestión y difusión de contenido institucional, noticias, comunicados y publicaciones dentro del entorno de CANACINTRA.

El sistema incorpora herramientas de administración de usuarios, gestión de publicaciones, control de permisos y moderación de contenido, permitiendo una comunicación eficiente entre administradores, autores y lectores.

---

# Arquitectura del Sistema

```text
Usuarios
    │
    ▼
Canacintra Blog (Django)
    │
    ▼
Base de Datos
(SQLite / MySQL)
```

---

# Descripción General

Canacintra Blog fue desarrollado como una plataforma de publicación y administración de contenido institucional.

Entre sus principales funcionalidades se encuentran:

- Registro e inicio de sesión de usuarios.
- Gestión de perfiles.
- Publicación de noticias y comunicados.
- Edición y eliminación de publicaciones.
- Administración de comentarios.
- Búsqueda de contenido.
- Gestión de roles y permisos.
- Administración de usuarios.
- Panel administrativo.
- Gestión de imágenes asociadas a publicaciones.

---

# Tecnologías Utilizadas

## Backend

- Python
- Django

## Frontend

- HTML5
- CSS3
- JavaScript
- Bootstrap

## Base de Datos

- SQLite
- MySQL

---

# Requisitos Previos

Antes de ejecutar el proyecto es necesario contar con:

- Python 3.10 o superior
- pip
- Git

Verificar instalación:

```bash
python --version
pip --version
```

---

# Clonar el Proyecto

```bash
git clone https://github.com/BlackFenix937/Canacintra.git
```

Entrar al directorio:

```bash
cd Canacintra
```

---

# Crear Entorno Virtual

## Windows

```bash
python -m venv canacintra_env
canacintra_env\Scripts\activate
```

## Linux / macOS

```bash
python3 -m venv canacintra_env
source canacintra_env/bin/activate
```

---

# Instalar Dependencias

```bash
pip install -r requirements.txt
```

---

# Configuración de Base de Datos

El proyecto incluye una base de datos SQLite lista para desarrollo:

```text
db.sqlite3
```

También se incluye un respaldo/exportación SQL:

```text
djangocintra.sql
```

Si se desea utilizar MySQL, configure los parámetros correspondientes dentro de:

```text
canacintra/settings.py
```

---

# Ejecutar el Proyecto

Aplicar migraciones:

```bash
python manage.py migrate
```

Iniciar servidor de desarrollo:

```bash
python manage.py runserver
```

Acceder desde:

```text
http://127.0.0.1:8000
```

---

# Estructura del Proyecto

```text
Canacintra/
│
├── .vscode/
├── canacintra/
├── core/
├── static/
├── templates/
│
├── db.sqlite3
├── djangocintra.sql
├── manage.py
├── requirements.txt
└── canacintra_env/
```

---

# Plantillas Principales

```text
templates/
│
├── index.html
├── all_news.html
├── vernoticia.html
├── search.html
│
├── login.html
├── register.html
│
├── perfil.html
├── perfil_editar.html
├── perfil_confirmar_eliminar.html
│
├── panel.html
├── permisos.html
├── roles.html
├── listusers.html
│
├── creapub.html
├── editpub.html
├── elimpub.html
├── mis_publicaciones.html
│
├── admcomen.html
├── admpub.html
│
└── subirfoto.html
```

---

# Gestión de Usuarios

El sistema incorpora:

- Registro de usuarios.
- Inicio de sesión.
- Cierre de sesión.
- Gestión de perfiles.
- Control de permisos.
- Gestión de roles.
- Administración de usuarios.

---

# Gestión de Publicaciones

Funcionalidades disponibles:

- Crear publicaciones.
- Editar publicaciones.
- Eliminar publicaciones.
- Visualizar noticias.
- Buscar contenido.
- Administrar publicaciones propias.
- Moderar publicaciones.

---

# Gestión de Comentarios

El sistema permite:

- Publicar comentarios.
- Moderar comentarios.
- Administrar contenido generado por usuarios.

---

# Módulos Principales

- Portal de noticias.
- Sistema de búsqueda.
- Administración de publicaciones.
- Administración de comentarios.
- Gestión de usuarios.
- Gestión de roles.
- Gestión de permisos.
- Perfil de usuario.
- Panel administrativo.

---

# Licencia

Proyecto desarrollado con fines académicos e institucionales.

---

# Autor

**BlackFenix937** || **Andy de Jesús González Alcázar**

Desarrollado con Django como plataforma de gestión y publicación de contenido institucional para CANACINTRA.
