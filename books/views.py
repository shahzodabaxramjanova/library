from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Author, Category, Book, Member, Borrowing
from .forms import AuthorForm, CategoryForm, BookForm, MemberForm, BorrowingForm
# Create your views here.



class Home(View):
    def get(self, request):
        return render(request, 'home.html')


class BookList(View):
    def get(self, request):
        q = request.GET.get('q')

        if q:
            book_list = Book.objects.filter(
                Q(title__icontains=q) |
                Q(author__first_name__icontains=q) |
                Q(author__last_name__icontains=q) |
                Q(category__title__icontains=q)
            ).order_by('-id')
        else:
            book_list = Book.objects.all().order_by('-id')

        paginator = Paginator(book_list, 6)
        page_number = request.GET.get('page')
        books = paginator.get_page(page_number)

        context = {'books': books, 'q': q}
        return render(request, 'book_list.html', context)
    
class AvailableBookList(View):
    def get(self, request):
        books = Book.objects.filter(is_available=True).order_by('-id')
        context = {'books': books}
        return render(request, 'book_list.html', context)


class DiscountBookList(View):
    def get(self, request):
        books = Book.objects.filter(is_discount=True).order_by('-id')
        context = {'books': books}
        return render(request, 'book_list.html', context)


class BookCreate(View):
    def get(self, request):
        form = BookForm()
        context = {'form': form}
        return render(request, 'book_create.html', context)

    def post(self, request):
        form = BookForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('book-list')

        context = {'form': form}
        return render(request, 'book_create.html', context)


class BookDetail(View):
    def get(self, request, pk):
        book = get_object_or_404(Book, pk=pk)

        context = {'book': book}
        return render(request, 'book_detail.html', context)


class BookUpdate(View):
    def get_object(self, pk):
        return Book.objects.filter(pk=pk).first()

    def get(self, request, pk):
        book = self.get_object(pk)
        form = BookForm(instance=book)

        context = {'form': form, 'book': book}
        return render(request, 'book_update.html', context)

    def post(self, request, pk):
        book = self.get_object(pk)
        form = BookForm(request.POST, request.FILES, instance=book)

        if form.is_valid():
            form.save()
            return redirect('book-detail', book.id)

        context = {'form': form, 'book': book}
        return render(request, 'book_update.html', context)


class BookDelete(View):
    def get_object(self, pk):
        return Book.objects.filter(pk=pk).first()

    def get(self, request, pk):
        book = self.get_object(pk)

        context = {'book': book}
        return render(request, 'book_delete.html', context)

    def post(self, request, pk):
        book = self.get_object(pk)
        book.delete()
        return redirect('book-list')


class AuthorList(View):
    def get(self, request):
        authors = Author.objects.all().order_by('first_name')

        context = {'authors': authors}
        return render(request, 'author_list.html', context)


class AuthorCreate(View):
    def get(self, request):
        form = AuthorForm()

        context = {'form': form}
        return render(request, 'author_create.html', context)

    def post(self, request):
        form = AuthorForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('author-list')

        context = {'form': form}
        return render(request, 'author_create.html', context)
    
class CategoryList(View):
    def get(self, request):
        categories = Category.objects.all().order_by('title')

        context = {'categories': categories}
        return render(request, 'category_list.html', context)
    
class CategoryCreate(View):
    def get(self, request):
        form = CategoryForm()
        context = {'form': form}
        return render(request, 'category_create.html', context)

    def post(self, request):
        form = CategoryForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('category-list')

        context = {'form': form}
        return render(request, 'category_create.html', context)


class MemberList(View):
    def get(self, request):
        q = request.GET.get('q')

        if q:
            member_list = Member.objects.filter(
                Q(first_name__icontains=q) |
                Q(last_name__icontains=q) |
                Q(phone__icontains=q)
            ).order_by('-id')
        else:
            member_list = Member.objects.all().order_by('-id')

        paginator = Paginator(member_list, 6)
        page_number = request.GET.get('page')
        members = paginator.get_page(page_number)

        context = {'members': members, 'q': q}
        return render(request, 'member_list.html', context)


class MemberCreate(View):
    def get(self, request):
        form = MemberForm()

        context = {'form': form}
        return render(request, 'member_create.html', context)

    def post(self, request):
        form = MemberForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('member-list')

        context = {'form': form}
        return render(request, 'member_create.html', context)


class BorrowingList(View):
    def get(self, request):
        borrowings = Borrowing.objects.all().order_by('-id')

        context = {'borrowings': borrowings}
        return render(request, 'borrowing_list.html', context)


class BorrowedBooks(View):
    def get(self, request):
        borrowings = Borrowing.objects.filter(is_returned=False).order_by('-id')

        context = {'borrowings': borrowings}
        return render(request, 'borrowed_books.html', context)


class ReturnedBooks(View):
    def get(self, request):
        borrowings = Borrowing.objects.filter(is_returned=True).order_by('-id')

        context = {'borrowings': borrowings}
        return render(request, 'returned_books.html', context)