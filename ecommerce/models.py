from django.db import models

# Create your models here.
class Contact(models.Model):
    fname=models.CharField(max_length=20)
    lname=models.CharField(max_length=20)
    email=models.EmailField(max_length=22)
    subject=models.CharField(max_length=20)
    message=models.TextField(max_length=100)

    def __str__(self):
      return self.fname +" "+ self.email
    
  
class Product(models.Model):
   product_id= models.AutoField
   product_name=models.CharField(max_length=50)
   category = models.CharField(max_length=40, default="")
   subcategory = models.CharField(max_length=40, default="")
   price = models.IntegerField(default=0)
   desc = models.TextField(max_length=400)
   image = models.ImageField(upload_to='images/')
   
   def __str__(self):
    return self.product_name +" | price : RS."+ str(self.price)
  
