from django.db import models
import datetime
from django.utils import timezone

COUNTRY_CHOICES = [
    ("IN", "India"),
    ("US", "United States"),
    ("UK", "United Kingdom"),
    ("CA", "Canada"),
    ("AU", "Australia"),
    ("DE", "Germany"),
    ("FR", "France"),
    ("IT", "Italy"),
    ("ES", "Spain"),
    ("CN", "China"),
    ("JP", "Japan"),
    ("KR", "South Korea"),
    ("RU", "Russia"),
    ("BR", "Brazil"),
    ("ZA", "South Africa"),
    ("MX", "Mexico"),
    ("AR", "Argentina"),
    ("SA", "Saudi Arabia"),
    ("AE", "United Arab Emirates"),
    ("SG", "Singapore"),
]
# Create your models here.
class Author(models.Model):
    first_name = models.CharField(max_length =100)
    last_name = models.CharField(max_length=100)
    bio = models.TextField()
    DOB = models.DateField()
    nationality = models.CharField(max_length=3, choices=COUNTRY_CHOICES)
    time_stamp = models.DateTimeField(auto_now_add=True)

    def full_name(self):
      return f'{self.first_name} {self.last_name}'
    
    class Meta:
        ordering = ["last_name", "first_name"]
    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Genre(models.Model):
    genre_name= models.CharField(max_length = 100, unique=True)
    slug = models.SlugField(max_length = 100,unique=True)
    des = models.TextField()

    def __str__(self):
        return self.genre_name
    
class Book(models.Model):
    format_choices = [("hardcover","Hardcover"), ("paperback","Paperback"), ("E-book","E-book")]
    availability_choices = [("In Stock","In Stock"), ("Out Of Stock","Out Of Stock")]

    title= models.CharField(max_length = 100)
    isbn = models.PositiveIntegerField(max_length= 13, unique=True)
    published_date = models.DateField()
    page_count = models.IntegerField()
    language = models.CharField()
    format = models.CharField(max_length = 10, choices = format_choices)
    Availability_flag = models.CharField(choices = availability_choices)
    time_stamp = models.DateTimeField(auto_now_add=True)
    multiple_authors = models.ManyToManyField(Author)
    genre = models.ManyToManyField(Genre)

    def __str__(self):
        return f'{self.title}'

class Review(models.Model):
    rating_choices = {("1", "1Star"), ("2", "2Star"), ("3", "3Star"), ("4", "4Star"), ("5", "5Star")}

    linked_book = models.ForeignKey(Book, on_delete=models.CASCADE)
    name = models.CharField(max_length= 100)
    rating = models.CharField(max_length= 2, choices = rating_choices)
    time_stamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name} rating {self.rating}'





