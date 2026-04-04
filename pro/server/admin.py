from django.contrib import admin
from .models import Author, Genre, Book, Review

class AuthorAdmin(admin.ModelAdmin):
    def book_count(self, obj):
        return obj.book_set.count()
    
    list_display = ("full_name","nationality", "book_count")
    search_fields = ("first_name",)
admin.site.register(Author, AuthorAdmin)

class GenreAdmin(admin.ModelAdmin):
    list_display = ("genre_name", "slug")
    search_fields = ("genre_name",)
admin.site.register(Genre, GenreAdmin)

class ReviewInLine(admin.TabularInline):
    model = Review
    extra = 2

class BooksAdmin(admin.ModelAdmin):
    list_display = ("title", "format", "Availability_flag", "published_date")
    search_fields = ("title", "isbn") 
    filter_horizontal = ("format","language", "Availability_flag", "genre")
    inlines = [ReviewInLine]


admin.site.register(Book, BooksAdmin)

class ReviewAdmin(admin.ModelAdmin):
    list_display = ("linked_book", "name", "rating")
    search_fields = ("linked_book", "rating")

admin.site.register(Review, ReviewAdmin)
