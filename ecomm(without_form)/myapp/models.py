from django.db import models
#from django.contrib.auth.models import User

# class Product(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     name = models.CharField(max_length=100)
#     price = models.FloatField()
#     quantity = models.IntegerField()

#     def __str__(self):
#         return self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    quantity = models.IntegerField()

    def __str__(self):
        return self.name
