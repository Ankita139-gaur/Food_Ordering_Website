from django.db import models
from django.conf import settings
# makemigrations- create changes and store in file
# migrate-apply the pending changes created by makemigrations
# Create your models here.

class Contact(models.Model):
    name=models.CharField(max_length=122)
    email=models.CharField(max_length=122)
    phone=models.CharField(max_length=12)
    text=models.TextField()
    date=models.DateField()
    def __str__(self):
        return self.name
    
class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    def __str__(self):
        return self.name
    
class CartItem(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)
    @property
    def total_price(self):
        return self.product.price * self.quantity
    def __str__(self):
        return f"{self.quantity} x {self.product.name}"
    
class Order(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    items = models.ManyToManyField(CartItem)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    ordered_at = models.DateTimeField(auto_now_add=True)
    completed = models.BooleanField(default=False)
    def __str__(self):
        return f"Order #{self.id} - {self.user.username}"
    
    # write python manage.py shell on terminal to enable it to wrtie Querries 
    # run model_name.objects>all() to print all the contacts stored in the admin site
    # use model_name.objects.filter() 
