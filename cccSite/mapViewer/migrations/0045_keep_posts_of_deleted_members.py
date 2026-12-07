# Generated for issue #150: posts and comments stay when their author deletes their account

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ("account", "0058_alter_member_name"),
        ("mapViewer", "0044_merge_0042_merge_20261119_1506_0043_widen_maptag_name"),
    ]

    operations = [
        migrations.AddField(
            model_name="mappost",
            name="author_deleted",
            field=models.BooleanField(default=False),
        ),
        migrations.AlterField(
            model_name="mappost",
            name="author",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                to="account.member",
            ),
        ),
        migrations.AlterField(
            model_name="postcomment",
            name="author",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name="post_comments",
                to="account.member",
            ),
        ),
    ]
