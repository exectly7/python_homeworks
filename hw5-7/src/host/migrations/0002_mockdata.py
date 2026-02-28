from django.db import migrations

def create_data(apps, schema_editor):
    user = apps.get_model('host', 'User')
    post = apps.get_model('host', 'Post')
    comment = apps.get_model('host', 'Comment')

    u1 = user.objects.create(username='user1')
    u2 = user.objects.create(username='user2')

    p1 = post.objects.create(text='test by user1', author=u1)
    p2 = post.objects.create(text='test by user2', author=u2)

    comment.objects.create(text='test comment by user1', post=p1)
    comment.objects.create(text='test comment by user2', post=p2)

class Migration(migrations.Migration):
    dependencies = [('host', '0001_initial')]
    operations = [migrations.RunPython(create_data, migrations.RunPython.noop)]
