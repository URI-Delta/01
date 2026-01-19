from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator, MinValueValidator
# Create your models here.



class Colleges(models.Model):
    CITY_CHOICE={
        ('Pune','Pune'),
        ('Mumbai','Mumbai'),
        ('Delhi','Delhi'),
        ('Bangalore','Bangalore'),
        ('Kolkata','Kolkata'),
        ('Chennai','Chennai'),
        
    }

    COURSE_CHOICE = {
        ('MBA','MBA'),
        ('MCA','MCA'),
        ('BCA','BCA'),
        ('B.COM','B.COM'),
        ('BBA','BBA'),
        ('B.Tech','B.Tech'),
    }

    RATING_CHOICE = {
        (1,'1'),
        (2,'2'),
        (3,'3'),
        (4,'4'),
        (5,'5'),
    }

    NAME = models.CharField(max_length=200)
    CITY = models.CharField(max_length=50,choices=CITY_CHOICE)
    COURSE = models.CharField(max_length=50,choices=COURSE_CHOICE)
    RATING = models.IntegerField(choices=RATING_CHOICE)
    FEES = models.PositiveIntegerField()
    DESCRIPTION = models.TextField(max_length=500)
    IMG = models.ImageField(upload_to="Photos",blank=True,null=True)
    MARKS = models.IntegerField(null=True, blank=True,validators=[MinValueValidator(0), MaxValueValidator(100)])


    def __str__(self):
        return self.NAME
    

    
class SavedProfile(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    college = models.ForeignKey(Colleges,on_delete=models.CASCADE)
    saved_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.college.NAME}"