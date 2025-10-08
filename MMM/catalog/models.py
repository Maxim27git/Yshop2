from django.db import models





class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to="products/", null=True)
    price = models.DecimalField(max_digits=9, decimal_places=2)
    charectory = models.TextField()
    is_active = models.BooleanField(default=False)


    def __str__(self):
        return self.name
