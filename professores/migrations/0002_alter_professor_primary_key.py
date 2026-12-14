from django.db import migrations, models


def populate_siape(apps, schema_editor):
    table = schema_editor.quote_name("professores_professor")
    cursor = schema_editor.connection.cursor()
    cursor.execute(
        "SELECT id FROM {0} ORDER BY id".format(table)
    )
    for row in cursor.fetchall():
        cursor.execute(
            "UPDATE {0} SET siape = %s WHERE id = %s".format(table),
            ["SIAPE-{0}".format(row[0]), row[0]],
        )


class Migration(migrations.Migration):
    dependencies = [
        ("professores", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="professor",
            name="siape",
            field=models.CharField(max_length=20, null=True),
        ),
        migrations.RunPython(populate_siape, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="professor",
            name="siape",
            field=models.CharField(max_length=20, primary_key=True),
        ),
        migrations.RemoveField(model_name="professor", name="id"),
    ]
