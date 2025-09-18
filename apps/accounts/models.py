from django.contrib.auth.models import User
from django.db import models

class Profile(models.Model):
    GENDER_CHOICES = (
        ('M', 'Male'),
        ('F', 'Female'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(default='static/images/account/default.jpg', upload_to='accounts/profile_pics/')
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True, null=True)
    city = models.CharField(max_length=50, blank=True, null=True)
    birthday = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.user.username


class Friend(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    users_friends = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='friends'
    )
    confirmed = models.BooleanField(default=False, verbose_name='Подтверждено')

    class Meta:
        verbose_name = 'Друг'
        verbose_name_plural = 'Друзья'

    def __str__(self):
        return f"{self.user.username} -> {self.users_friends.username} ({'✔' if self.confirmed else '✖'})"
