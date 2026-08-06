from django.db import models

class Type(models.Model):
    nomi = models.CharField(max_length=100)
    def __str__(self):
        return self.nomi


class Portfolio(models.Model):
    nomi = models.CharField(max_length=100)
    company_name = models.CharField(max_length=100)
    date = models.DateField()
    url = models.URLField()
    malumot = models.TextField()
    tur = models.ForeignKey(Type,on_delete=models.CASCADE)
    rasm1 = models.ImageField(upload_to='portfolio')
    rasm2 = models.ImageField(upload_to='portfolio', null=True, blank=True)
    rasm3 = models.ImageField(upload_to='portfolio', null=True, blank=True)

class Service(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50, default='⚙️')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Service"
        verbose_name_plural = "Services"


class Team(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    bio = models.TextField()
    image = models.ImageField(upload_to='team/')
    
    # ✅ SOCIAL MEDIA FIELDS:
    twitter = models.URLField(blank=True, null=True)
    facebook = models.URLField(blank=True, null=True)
    instagram = models.URLField(blank=True, null=True)
    linkedin = models.URLField(blank=True, null=True)
    youtube = models.URLField(blank=True, null=True)  # ✅ lowercase!
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Team Member"
        verbose_name_plural = "Team Members"
        
        
class Murojaat(models.Model):
    name = models.CharField(max_length=30)
    mail = models.EmailField(max_length=40)
    title = models.CharField(max_length=50)
    text = models.TextField()
    date = models.DateField()
    
    