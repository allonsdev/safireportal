from django.db import models
from django.urls import reverse
from django.db import models
from django.contrib.auth.models import User
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
from django.core.exceptions import ValidationError
from django.urls import reverse
from django.db.models.signals import pre_save
from .models import *
# Create your models here.

class Blog(models.Model):
    time_period = models.CharField(max_length=300,blank=True, null=True)
    title = models.CharField(max_length=300,blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    arthur = models.CharField(max_length=300,blank=True, null=True)
    org = models.CharField(max_length=300,blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    date_event = models.DateTimeField()
    picture = models.ImageField(upload_to='pic/',default='default.png')
    

    def __str__(self):
        return self.title


class CaseStudy(models.Model):
    time_period = models.CharField(max_length=300,blank=True, null=True)
    title = models.CharField(max_length=300,blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    author = models.CharField(max_length=300,blank=True, null=True)
    location = models.CharField(max_length=300,blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    date_event = models.DateTimeField(blank=True, null=True)
    document = models.FileField(upload_to='cv/',blank=True, null=True)
    picture = models.ImageField(upload_to='pic/',default='default.png')
    

    def __str__(self):
        return self.title



class SocialMedia(models.Model):
    

    
    def __str__(self):
        return self.title


class Events(models.Model):
    time_period = models.CharField(max_length=300,blank=True, null=True)
    title = models.CharField(max_length=300,blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    funder = models.CharField(max_length=300,blank=True, null=True)
    contact = models.CharField(max_length=300,blank=True, null=True)
    email = models.CharField(max_length=300,blank=True, null=True)
    website = models.CharField(max_length=300,blank=True, null=True)
    location = models.CharField(max_length=300,blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    date_event = models.DateTimeField()
    picture = models.ImageField(upload_to='pic/',default='default.png')
    
    def __str__(self):
        return self.title



class About(models.Model):

    def __str__(self):
        return self.title


class Gallery(models.Model):
    time_period = models.CharField(max_length=300,blank=True, null=True)
    title = models.CharField(max_length=300,blank=True, null=True)
    description = models.CharField(max_length=300,blank=True, null=True)
    project = models.CharField(max_length=300,blank=True, null=True)
    location = models.CharField(max_length=300,blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    picture = models.ImageField(upload_to='pic/',default='default.png')
    

    def __str__(self):
        return self.title

class Projects(models.Model):
    time_period = models.CharField(max_length=300,blank=True, null=True)
    title = models.CharField(max_length=300,blank=True, null=True)
    description = models.TextField(max_length=3000,blank=True, null=True)
    funder = models.CharField(max_length=300,blank=True, null=True)
    location = models.CharField(max_length=300,blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    profile = models.ImageField(upload_to='pic/',default='default.png')
    


    def __str__(self):
        return self.title


class StrategicPillars(models.Model):
    title = models.CharField(max_length=300,blank=True, null=True)
    description = models.TextField(max_length=3000,blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    pic = models.ImageField(upload_to='pic/',default='default.png')
    


    def __str__(self):
        return self.title




class Team(models.Model):
    name = models.CharField(max_length=300,blank=True, null=True)
    surname = models.CharField(max_length=300,blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    facebook =models.CharField(max_length=300,blank=True, null=True)
    insta =models.CharField(max_length=300,blank=True, null=True)
    twitter =models.CharField(max_length=300,blank=True, null=True)
    whatsapp =models.CharField(max_length=300,blank=True, null=True)
    position = models.CharField(max_length=300,blank=True, null=True)
    profile = models.ImageField(upload_to='pic/',default='default.png')
    
    
    def __str__(self):
        return self.name