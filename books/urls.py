from django.urls import path
from .views import *


urlpatterns = [
    path('', Home.as_view(), name='home'),
    path('books/', BookList.as_view(), name='book-list'),
    path('books/create/', BookCreate.as_view(), name='book-create'),
    path('books/<int:pk>/', BookDetail.as_view(), name='book-detail'),
    path('books/update/<int:pk>/', BookUpdate.as_view(), name='book-update'),
    path('books/delete/<int:pk>/', BookDelete.as_view(), name='book-delete'),
    path('books/available/', AvailableBookList.as_view(), name='available-books'),
    path('books/discount/', DiscountBookList.as_view(), name='discount-books'),
    path('authors/', AuthorList.as_view(), name='author-list'),
    path('authors/create/', AuthorCreate.as_view(), name='author-create'),
    path('categories/', CategoryList.as_view(), name='category-list'),
    path('categories/create/', CategoryCreate.as_view(), name='category-create'),
    path('members/', MemberList.as_view(), name='member-list'),
    path('members/create/', MemberCreate.as_view(), name='member-create'),
    path('borrowings/', BorrowingList.as_view(), name='borrowing-list'),
    path('borrowings/borrowed/', BorrowedBooks.as_view(), name='borrowed-books'),
    path('borrowings/returned/', ReturnedBooks.as_view(), name='returned-books'),
]