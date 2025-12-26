from django.db import models

# Create your models here.
class Member(models.Model):
    firstName=models.CharField(max_length=50)
    lastName=models.CharField(max_length=50)
    phone=models.IntegerField(null=True)# as we have inserted some Member objects' data before adding this field
    joined_date=models.DateField(null=True)
    slug= models.SlugField(default="", null=False)

    # def __str__(self):
    #     return f"{self.firstName}" 