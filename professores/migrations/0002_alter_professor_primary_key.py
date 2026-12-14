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


def promote_siape_to_primary_key(apps, schema_editor):
    """Troca a PK de `id` para `siape` sem depender do estado anterior.

    Ao recriar a tabela (SQLite), o Django troca a PK de `id` para `siape` e o
    `AlterField` seguinte tentaria definir a PK de novo ("multiple primary
    keys"). Se o `id` ja nao existe, a PK `siape` tambem ja esta aplicada.
    """
    Professor = apps.get_model("professores", "Professor")
    table = schema_editor.quote_name(Professor._meta.db_table)
    connection = schema_editor.connection
    with connection.cursor() as cursor:
        columns = {
            column.name
            for column in connection.introspection.get_table_description(cursor, Professor._meta.db_table)
        }
    if "id" in columns:
        schema_editor.alter_field(
            Professor,
            Professor._meta.get_field("siape"),
            Professor._meta.get_field("siape"),
        )
    # A coluna obsoleta (quando existir) em bancos sem suporte a ALTER fica a
    # cargo do RemoveField de `id` abaixo.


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
        migrations.RunPython(promote_siape_to_primary_key, migrations.RunPython.noop),
        migrations.RemoveField(model_name="professor", name="id"),
    ]
