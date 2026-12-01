from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('horarios.urls')),
]


# Las fotos de los alumnos (media/) se sirven siempre, también en
# producción con DEBUG=False. Antes solo se servían con DEBUG=True,
# por eso en la web la foto daba 404 aunque sí estaba subida.
# Es un colegio con pocas fotos, así que servirlas con Django es
# suficiente. OJO: en Render el archivo se pierde cuando el servicio
# redepliega o reinicia (disco efímero); para que las fotos duren
# siempre haría falta un disco persistente o un servicio como
# Cloudinary, eso sería otro cambio.
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
