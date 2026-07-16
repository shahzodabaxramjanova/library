from django.db import models


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Author(BaseModel):
    first_name = models.CharField(max_length=120)
    last_name = models.CharField(max_length=120)
    birth_year = models.PositiveIntegerField()
    death_year = models.PositiveIntegerField(blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Category(BaseModel):
    title = models.CharField(max_length=120)

    def __str__(self):
        return self.title


class Book(BaseModel):
    title = models.CharField(max_length=120)
    description = models.TextField(null=True, blank=True)
    price = models.PositiveIntegerField()
    pages = models.PositiveIntegerField()
    image = models.ImageField(upload_to="books/", default="default.jpg")
    is_available = models.BooleanField(default=True)
    is_discount = models.BooleanField(default=False)

    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

    def __str__(self):
        return f"Author: {self.author.first_name} {self.author.last_name} | Category: {self.category.title} | Book: {self.title}"


class Member(BaseModel):
    first_name = models.CharField(max_length=120)
    last_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Borrowing(BaseModel):
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)

    borrow_date = models.DateField()
    return_date = models.DateField()
    is_returned = models.BooleanField(default=False)

    def __str__(self):
        return f"Member: {self.member.first_name} {self.member.last_name} | Book: {self.book.title}"