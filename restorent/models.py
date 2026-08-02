from django.db import models

# Create your models here.


class Food(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField()
    price=models.DecimalField(max_digits=6,decimal_places=2)
    image=models.ImageField(upload_to="foods/")

    def __str__(self):
        return self.name

class Order(models.Model):
    customer_name=models.CharField(max_length=100)
    phone=models.CharField(max_length=15)
    food_item=models.ForeignKey(Food,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField()

    def __str__(self):
        return f"{self.customer_name} - {self.food_item}"


    
