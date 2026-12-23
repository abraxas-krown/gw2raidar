from django.db import migrations, models


class Migration(migrations.Migration):
    """Quick Play areas, told apart by a flag. Existing encounters are not moved."""

    dependencies = [
        ('raidar', '0061_encounter_boss_health'),
    ]

    operations = [
        migrations.AddField(
            model_name='area',
            name='is_qp',
            field=models.BooleanField(default=False),
        ),
        migrations.AlterUniqueTogether(
            name='area',
            unique_together={('name', 'is_cm', 'is_lcm', 'is_qp')},
        ),
        migrations.AlterModelOptions(
            name='area',
            options={'ordering': ('name', 'is_qp', 'is_lcm', 'is_cm')},
        ),
    ]
