from django.db import models
import os
import datetime




# Create your models here.
def get_file_path(request, filename):
    orginal_filename = filename
    nowTime = datetime.datetime.now().strftime('%Y%n%d%H:%%M:%S')
    filename = "%s%s" % (nowTime, orginal_filename)
    return os.path.join('uploads/', filename)

class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2,blank=True, null=True)
    image = models.ImageField(upload_to='product/', blank=True, null=True)

    def __str__(self):
        return self.name

class CartItem(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.product.name}( {self.quantity})"

    def get_total_price(self):
        return self.product.price * self.quantity

