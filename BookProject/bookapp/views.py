from django.shortcuts import render, redirect, get_object_or_404
from .models import Book

def book_list(request):          # Read
    return render(request, 'list.html', {'books': Book.objects.all()})

def add_book(request):           # Create
    if request.method == 'POST':
        Book.objects.create(
            title=request.POST['title'],
            author=request.POST['author'],
            price=request.POST['price'])
        return redirect('book_list')
    return render(request, 'add.html')

def update_price(request, id):   # Update
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        book.price = request.POST['price']
        book.save()
        return redirect('book_list')
    return render(request, 'update.html', {'book': book})

def delete_book(request, id):    # Delete
    get_object_or_404(Book, id=id).delete()
    return redirect('book_list')