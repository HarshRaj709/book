from django.db import models
from django.contrib.auth.models import User


class TimestampedModel(models.Model):
    """
    An abstract base class model that provides self-updating 'created' and 'modified' fields.
    """
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

# Create your models here.
class Book(TimestampedModel):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    description = models.TextField()
    published_date = models.DateField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='books_created')

    
    def __str__(self):
        return self.title
    

class Review(TimestampedModel):
    book = models.ForeignKey(Book, related_name='reviews', on_delete=models.CASCADE)
    user = models.CharField(max_length=255)  
    rating = models.IntegerField()
    comment = models.TextField()

    def __str__(self):
        return f'Review for {self.book.title} by {self.user}'