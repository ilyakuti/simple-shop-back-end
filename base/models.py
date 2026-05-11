from django.db import models

# Create your models here.

class Product(models.Model):
    product_image = models.ImageField (upload_to="products", null=True)
    product_name = models.CharField (max_length=127, null=True)
    product_price = models.DecimalField (max_digits=12, decimal_places=2,null=True)
    product_description = models.TextField (max_length=2047, null=True)
    
    def __str__(self):
        return self.product_name