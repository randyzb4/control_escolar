# Conducta de alumno por trimestre (Mala / Regular / Buena).
# Generada a mano siguiendo el estilo de 0020. No correr makemigrations
# para este cambio: este archivo YA es la migración.

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('horarios', '0020_alumno_telefono_responsable'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='ConductaAlumno',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('conducta', models.CharField(blank=True, choices=[('mala', 'Mala'), ('regular', 'Regular'), ('buena', 'Buena')], help_text='Conducta del alumno en este trimestre', max_length=20, null=True)),
                ('fecha_actualizacion', models.DateTimeField(auto_now=True)),
                ('alumno', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='conductas', to='horarios.alumno')),
                ('trimestre', models.ForeignKey(help_text='Trimestre (Periodo de tipo trimestre) al que corresponde esta conducta', on_delete=django.db.models.deletion.CASCADE, related_name='conductas', to='horarios.periodo')),
                ('capturada_por', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='conductas_capturadas', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'verbose_name': 'Conducta de alumno',
                'verbose_name_plural': 'Conductas de alumnos',
                'unique_together': {('alumno', 'trimestre')},
            },
        ),
    ]
