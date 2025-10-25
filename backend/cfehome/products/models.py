from django.db import models
from django.conf import settings

# Create your models here.
User = settings.AUTH_USER_MODEL
class product(models.Model):
    user = models.ForeignKey(User, null=True, on_delete=models.SET_NULL, default=1)
    title = models.CharField(max_length=120)
    content = models.TextField(max_length=2222,null=True,blank=True)
    price = models.DecimalField(max_digits=2000, decimal_places=2, default=99.99)

    @property
    def sale_price(self):
        return "%2f" %(float(self.price)*0.8)
    
    def get_discount(self):
        return "122"