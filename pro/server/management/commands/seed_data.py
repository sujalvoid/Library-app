from django.core.management.base import BaseCommand
from server.models import Author, Genre, Book, Review
from django.utils.text import slugify
from datetime import date

class Command(BaseCommand):
    help = "Seed simple data"

    def handle(self, *args, **kwargs):

       
        #if Author.objects.exists():
            #print("Data already exists")
            #return

        
        a1 = Author.objects.create(first_name="Arundhati", last_name="Roy", bio="Famous Indian author", DOB=date(1961,11,24), nationality="IN")
        a2 = Author.objects.create(first_name="Chetan", last_name="Bhagat", bio="Popular Indian writer", DOB=date(1974,4,22), nationality="IN")
        a3 = Author.objects.create(first_name="Ruskin", last_name="Bond", bio="Story writer", DOB=date(1934,5,19), nationality="IN")
        a4 = Author.objects.create(first_name="Jhumpa", last_name="Lahiri", bio="Known for fiction", DOB=date(1967,7,11), nationality="US")
        a5 = Author.objects.create(first_name="Amish", last_name="Tripathi", bio="Mythology writer", DOB=date(1974,10,18), nationality="IN")

       
        g1 = Genre.objects.create(genre_name="Fiction", slug=slugify("Fiction"), des="Fiction books")
        g2 = Genre.objects.create(genre_name="Romance", slug=slugify("Romance"), des="Love stories")
        g3 = Genre.objects.create(genre_name="Mythology", slug=slugify("Mythology"), des="Mythological books")

       
        b1 = Book.objects.create(title="The Silent River", isbn="1234567890123", published_date=date(2020,1,1), page_count=200, language="EN", format="hardcover")
        b2 = Book.objects.create(title="Love in Rain", isbn="1234567890124", published_date=date(2021,2,2), page_count=180, language="EN", format="paperback")
        b3 = Book.objects.create(title="Forest Tales", isbn="1234567890125", published_date=date(2019,3,3), page_count=150, language="EN", format="E-book")
        b4 = Book.objects.create(title="City Life", isbn="1234567890126", published_date=date(2022,4,4), page_count=220, language="EN", format="paperback")
        b5 = Book.objects.create(title="Shiva Story", isbn="1234567890127", published_date=date(2018,5,5), page_count=300, language="EN", format="hardcover")
        b6 = Book.objects.create(title="Hidden Truth", isbn="1234567890128", published_date=date(2020,6,6), page_count=210, language="EN", format="paperback")
        b7 = Book.objects.create(title="Broken Love", isbn="1234567890129", published_date=date(2021,7,7), page_count=170, language="EN", format="E-book")
        b8 = Book.objects.create(title="Hill Stories", isbn="1234567890130", published_date=date(2019,8,8), page_count=160, language="EN", format="paperback")
        b9 = Book.objects.create(title="War of Gods", isbn="1234567890131", published_date=date(2017,9,9), page_count=350, language="EN", format="hardcover")
        b10 = Book.objects.create(title="Forever Us", isbn="1234567890132", published_date=date(2023,10,10), page_count=190, language="EN", format="paperback")

        
        b1.authors.add(a1); b1.genres.add(g1)
        b2.authors.add(a2); b2.genres.add(g2)
        b3.authors.add(a3); b3.genres.add(g1)
        b4.authors.add(a4); b4.genres.add(g2)
        b5.authors.add(a5); b5.genres.add(g3)
        b6.authors.add(a1); b6.genres.add(g1)
        b7.authors.add(a2); b7.genres.add(g2)
        b8.authors.add(a3); b8.genres.add(g1)
        b9.authors.add(a5); b9.genres.add(g3)
        b10.authors.add(a4); b10.genres.add(g2)

        
        Review.objects.create(linked_book=b1, name="Rahul", rating="5", comment="Amazing")
        Review.objects.create(linked_book=b2, name="Amit", rating="4", comment="Nice")
        Review.objects.create(linked_book=b3, name="Neha", rating="3", comment="Okay")
        Review.objects.create(linked_book=b4, name="Priya", rating="5", comment="Loved it")
        Review.objects.create(linked_book=b5, name="Karan", rating="4", comment="Great")
        Review.objects.create(linked_book=b6, name="Riya", rating="3", comment="Average")
        Review.objects.create(linked_book=b7, name="Sahil", rating="2", comment="Not good")
        Review.objects.create(linked_book=b8, name="Ankit", rating="4", comment="Interesting")
        Review.objects.create(linked_book=b9, name="Pooja", rating="5", comment="Awesome")
        Review.objects.create(linked_book=b10, name="Vikas", rating="4", comment="Good")

        
        Review.objects.create(linked_book=b1, name="User1", rating="4")
        Review.objects.create(linked_book=b2, name="User2", rating="5")
        Review.objects.create(linked_book=b3, name="User3", rating="2")
        Review.objects.create(linked_book=b4, name="User4", rating="3")
        Review.objects.create(linked_book=b5, name="User5", rating="5")
        Review.objects.create(linked_book=b6, name="User6", rating="4")
        Review.objects.create(linked_book=b7, name="User7", rating="3")
        Review.objects.create(linked_book=b8, name="User8", rating="5")
        Review.objects.create(linked_book=b9, name="User9", rating="4")
        Review.objects.create(linked_book=b10, name="User10", rating="5")

        print("Done Data inserted successfully")