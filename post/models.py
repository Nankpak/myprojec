from django.db import models



class posts(models.Model):
    title = models.CharField( max_length=50)
    body = models.TextField()
    slug = models.SlugField()
    date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    
# Create your models here.
