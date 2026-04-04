from django.contrib import admin
from .models import Author, Genre, Book, Review

class AuthorAdmin(admin.ModelAdmin):
    def book_count(self, obj):
        return obj.book_set.count()
    
    list_display = ("full_name","nationality", "book_count")
    search_fields = ("first_name",)
admin.site.register(Author, AuthorAdmin)

class GenreAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("genre_name",)}
    list_display = ("genre_name", "slug")
    search_fields = ("genre_name",)
admin.site.register(Genre, GenreAdmin)

class ReviewInLine(admin.TabularInline):
    model = Review
    extra = 1

class BooksAdmin(admin.ModelAdmin):
    list_filter = ("format", "availability_flag", "genres")
    list_display = ("title", "format", "availability_flag", "published_date")
    search_fields = ("title", "isbn") 
    filter_horizontal = ("genres",)
    inlines = [ReviewInLine]


admin.site.register(Book, BooksAdmin)

class ReviewAdmin(admin.ModelAdmin):
    list_display = ("linked_book", "name", "rating")
    search_fields = ("linked_book", "rating")

admin.site.register(Review, ReviewAdmin)
