q1. How do you get all books created by a specific user?

>>> book = Book.objects.get(created_by__username="harsh")
>>> print(book)
lord of ring



q2. How do you get the created_by (User) of a given book?
>>> book = Book.objects.get(id=1)
>>> print(book.created_by)
harshsahu

q3. How do you find all reviews for a specific book?
>>> from books.models import Book,Review
>>> book = Book.objects.get(id=3)
>>> print(book.reviews.all())
<QuerySet [<Review: Review for Harry potter by adam>, <Review: Review for Harry potter by mohan>]>
>>> for b in book.reviews.all():
...     print(b.rating)
... 
2
4

q4. How do you get the author name of a book with title "harry potter"?
book = Book.objects.get(title="Harry potter")
>>> print(book.author)
james rolling


q5. How do you get the published date of a book that has ID 10?
>>> book = Book.objects.get(id=4)
>>> print(book.published_date)
2025-07-23

Reverse Relation

q6. How do you get all books created by the user rahul using reverse relation?
>>> from django.contrib.auth.models import User
>>> user = User.objects.get(username="harsh")
>>> print(user.books_created.all())
<QuerySet [<Book: lord of ring>]>
>>> books = user.books_created.all()
>>> for book in books:
...     print(book.title)
... 
lord of ring


q7. How do you find all users who have written at least one review?
>>> user = Review.objects.values("user")
>>> print(user
... )
<QuerySet [{'user': 'adam'}, {'user': 'mohan'}, {'user': 'harsh'}, {'user': 'admin'}, {'user': 'malkov'}]>
>>> for u in user:
...     print(u['user'])
... 
adam
mohan
harsh
admin
malkov


q8. How do you get all reviews written for the book titled "lord of ring"?
>>> book = Book.objects.get(title="lord of ring")
>>> reviews=book.reviews.all()
>>> for review in reviews:
...     print(review)
... 
Review for lord of ring by harsh
Review for lord of ring by malkov

q9.How do you list the number of reviews each book has?
>>> books = Book.objects.all()
>>> for book in books:
...     for review in book.reviews.all():  # use .all() to get related Review objects
...         print(review.comment)

                    optimized

>>> books = Book.objects.prefetch_related("reviews")
>>> for book in books:
...     for review in book.reviews.all():
...             print(review.comment)

                    count
>>> books = Book.objects.prefetch_related("reviews")
>>> for book in books:
...     print(book.reviews.all().count())


q10. How do you get all reviews written for books created by a specific user?
>>> reviews = Review.objects.filter(book__created_by__username="harsh")
>>> for review in reviews:
...     print(review.comment)

                        more optimized
    
reviews = Review.objects.select_related('book', 'book__created_by')\
                        .filter(book__created_by__username="harsh")

for review in reviews:
    print(review.comment)
    print(review.book.title)               # no extra query
    print(review.book.created_by.username) # no extra query



q11. How do you get all ratings given to books authored by "harsh"?
>>> review = Review.objects.filter(book__author = "harsh")
>>> for re in review:
...     print(re.rating)


q12. How do you find all books where reviews have rating greater than 4?
books = Book.objects.filter(reviews__rating__gt=4).distinct()
for book in books:
    print(book.title)


q13. How do you get all books reviewed by users named "John"?
>>> books = Book.objects.filter(reviews__user = "malkov").distinct()
>>> for book in books:
...     print(book.title)

q14. How do you get all users who reviewed books authored by "mohan"?

>>> users = Review.objects.filter(book__author = "mohan").values_list("user",flat=True).distinct()
>>> for user in users:
...     print(user)
... 
adam
mohan
harsh
malkov

q15. How do you get the average rating of each book?
from django.db.models import Avg

books = Book.objects.annotate(avg_rating=Avg('reviews__rating'))

for book in books:
    print(f"{book.title} → Average Rating: {book.avg_rating}")


q16. How do you get total number of reviews on each book?
>>> from django.db.models import Count
>>> counts = Book.objects.annotate(total = Count("reviews"))
>>> for count in counts:
...     print(count.total)


q17. How do you find the book with the highest average rating?
>>> from django.db.models import Max
>>> book = Book.objects.annotate(max=Max("reviews__rating")).order_by("-max").first()
>>> print(book)
lord of ring

q18. How do you find the book with the most reviews?
>>> book = Book.objects.annotate(max=Count("reviews")).order_by("max").last()
>>> print(book)
lord of ring

q19. How do you get books published before a certain date?
>>> books = Book.objects.filter(published_date__lt="2025-08-04")
>>> for book in books:
...     print(book.title)

q20. How do you get reviews with rating between 3 and 5?
>>> books = Book.objects.filter(reviews__rating__range=(4, 5)).distinct()
>>> for book in books:
...     print(book.title)

q21. apply on avg_rating
>>> books = Book.objects.annotate(avg=Avg("reviews__rating")).filter(avg__range=(4,5))
>>> for book in books:
...     print(book.title)
... 
lord of ring


q22. How do you find books with no reviews?
>>> books = Book.objects.filter(reviews__isnull=True)
>>> for book in books:
...     print(book.title)

q23. How do you get books where the description contains the word "jx"?
>>> books = Book.objects.filter(description__icontains="jx")
>>> for book in books:
...     print(book.title)


optimized query

q24. How do you efficiently fetch all books with their creator details?
>>> books = Book.objects.select_related("created_by")
>>> for book in books:
...     print(book.created_by.username)
... 

q25. How do you reduce DB hits when accessing book reviews in a loop?
>>> books = Book.objects.prefetch_related("reviews")
    for book in books:
        for review in book.reviews.all():
             print(review.comment)


q26. How do you retrieve books along with the total number of reviews using one query?

>>> total = Book.objects.annotate(total=Count("reviews"))
>>> for to in total:
...     print(to.total)