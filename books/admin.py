from django.contrib import admin
from .models import Author, Category, Book, Member, Borrowing
# Register your models here.

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    search_fields = ["first_name", "last_name"]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ["title"]


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    search_fields = ["title"]
    list_filter = ["category", "is_available", "is_discount"]


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    search_fields = ["first_name", "last_name", "phone"]
    list_filter = ["is_active"]


@admin.register(Borrowing)
class BorrowingAdmin(admin.ModelAdmin):
    search_fields = ["member__first_name", "book__title"]
    list_filter = ["is_returned", "borrow_date"]