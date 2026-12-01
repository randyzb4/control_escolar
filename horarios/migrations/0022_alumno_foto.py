# Foto del alumno (opcional, se muestra en el Cuadro de Honor).
# Generada a mano siguiendo el estilo de 0021. No correr makemigrations
# para este cambio: este archivo YA es la migración.

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('horarios', '0021_conductaalumno'),
    ]

    operations = [
        migrations.AddField(
            model_name='alumno',
            name='foto',
            field=models.ImageField(blank=True, help_text='Foto del alumno (opcional). Se muestra en el Cuadro de Honor.', null=True, upload_to='alumnos/'),
        ),
    ]
