from django.db import migrations


class Migration(migrations.Migration):
    """Drops EraUserStore, whose model was removed in a36cb46 without a migration."""

    dependencies = [
        ('raidar', '0062_area_quick_play'),
    ]

    operations = [
        migrations.DeleteModel(
            name='EraUserStore',
        ),
    ]
