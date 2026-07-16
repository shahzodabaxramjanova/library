from django import forms
from .models import Author, Category, Book, Member, Borrowing


class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = "__all__"


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = "__all__"
        

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = "__all__"


class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = "__all__"


class BorrowingForm(forms.ModelForm):
    class Meta:
        model = Borrowing
        fields = "__all__"