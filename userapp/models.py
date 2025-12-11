from django.db import models
from django.contrib.auth.models import User

from bookapp.models import Book

# Create your models here. class's
# class Cart(models.Model):
#     user=models.OneToOneField(User,on_delete=models.CASCADE)
#     items=models.ManyToManyField(Book)

# class cartItem(models.Model):
#     cart=models.ForeignKey(Cart,on_delete=models.CASCADE)
#     book=models.ForeignKey(Book,on_delete=models.CASCADE)
#     quantity=models.PositiveIntegerField(default=1)


class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.username}'s Cart"


class cartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.book.title} ({self.quantity})"
