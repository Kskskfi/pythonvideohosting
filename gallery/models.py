from django.db import models
from django.contrib.auth.models import User

class Video(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='videos', verbose_name="Пользователь")
    video_file = models.FileField(upload_to='videos/', verbose_name="Видео")
    title = models.CharField(max_length=255, verbose_name="Название видео")
    description = models.TextField(blank=True, null=True, verbose_name="Описание")
    uploaded_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата загрузки")

    def __str__(self):
        return f"Видео {self.id} от '{self.user.username}'"

    def like_count(self):
        return self.likes.filter(is_like=True).count()

    def dislike_count(self):
        return self.likes.filter(is_like=False).count()

    class Meta:
        verbose_name = "Видео"
        verbose_name_plural = "Видео"

class Comment(models.Model):
    video = models.ForeignKey(Video, on_delete=models.CASCADE, related_name='comments', verbose_name="Видео")
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    text = models.TextField(verbose_name="Текст комментария")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return f"Комментарий от {self.user.username} к видео {self.video}"

    class Meta:
        verbose_name = "Комментарий"
        verbose_name_plural = "Комментарии"

class Like(models.Model):
    video = models.ForeignKey(Video, on_delete=models.CASCADE, related_name='likes', verbose_name="Видео")
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    is_like = models.BooleanField(default=True, verbose_name="Лайк (True) или дизлайк (False)")

    def __str__(self):
        return f"{'Лайк' if self.is_like else 'Дизлайк'} от {self.user.username} к видео {self.video}"

    class Meta:
        verbose_name = "Лайк/Дизлайк"
        verbose_name_plural = "Лайки/Дизлайки"
        unique_together = ('video', 'user')
