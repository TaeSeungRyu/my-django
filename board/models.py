from django.db import models
from django.conf import settings


class Post(models.Model):

    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    view_count = models.IntegerField(default=0)

    # 작성자 추가
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        related_name="posts",
    )

    def __str__(self):
        return self.title

#python manage.py makemigrations board
#python manage.py migrate        