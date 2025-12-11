from django.http import HttpResponse
from django.shortcuts import render,redirect

from bookapp.form import AuthorForm, BookForm
from .models import Author, Book,userProfile,loginTable
from django.core.paginator import Paginator
from django.core.paginator import EmptyPage
from django.db.models import Q
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib import auth
# from .form import AuthorForm,BookForm
# Create your views here.

# def creatBook(request):
#     books=Book.objects.all()
#     if request.method=='POST':
#         title=request.POST.get('title')
#         price=request.POST.get('price')
#         image=request.FILES.get('image')
#         book=Book(title=title,price=price,image=image)
#         book.save()
#     return render(request,'main/book.html',{'books':books})
def bookList(request):
    books = Book.objects.all()
    paginator=Paginator(books,3)
    page_number=request.GET.get('page')
    try:
        page=paginator.get_page(page_number)
    except EmptyPage:
        page=paginator.page(page_number.num_pages)
    return render(request, 'main/booklist.html', {'books': books,'page':page})

def detailsView(request,book_id):
    book=Book.objects.get(id=book_id)
    return render(request,'main/detailsview.html',{'book':book})

def updateBook(request,book_id):
    book=Book.objects.get(id=book_id)
    authors = Author.objects.all()
    if request.method=='POST':
        title=request.POST.get('title')
        price=request.POST.get('price')
        author_id = request.POST.get('author')
        book.author = Author.objects.get(id=author_id)
        quantity=request.POST.get('quantity')
        if request.FILES.get('image'):
          image = request.FILES.get('image')
          book.image=image
        book.title=title
        book.price=price
        book.quantity=quantity
        book.save()
        return redirect('/')
    return render(request,'main/updatebook.html',{'book':book,'authors':authors})

def deleteBook(request,book_id):
    book=Book.objects.get(id=book_id)
    if request.method=='POST':
        book.delete()
        return redirect('/')
    return render(request,'main/deletebook.html',{'book':book})

def creatBook(request):
    books=Book.objects.all()
    if request.method=='POST':
        form=BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form=BookForm()
    return render(request,'main/book.html',{'form':form,'books':books})

def creatAuthor(request):
    if request.method=='POST':
        form=AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form=AuthorForm()
    return render(request,'main/book.html',{'form':form})

def index(request):
    return render(request,'main/base.html')

def searchBook(request):
    query=None
    books=None
    if 'q' in request.GET:
        query=request.GET.get('q')
        books=Book.objects.filter(Q(title__icontains=query)|Q(author__name__icontains=query))
    else:
        books= []
    context={'books':books,'query':query}
    return render(request,'main/search.html',context)



def logoutUser(request):
    auth.logout(request)
    return redirect('login')

def homePage(request):
    return render(request,'main/home.html')


def registerUser(request):
    userprofile=userProfile()
    logintable=loginTable()
    if request.method=='POST':
        userprofile.username=request.POST['username']
        userprofile.password=request.POST['password']
        userprofile.password1=request.POST['password1']
        logintable.username=request.POST['username']
        logintable.password=request.POST['password']
        logintable.password1=request.POST['password1']
        logintable.type='user'
        if request.POST['password']==request.POST['password1']:
            userprofile.save()
            logintable.save()
            messages.info(request,'Registration successful')
            return redirect('login')
        else:
            messages.info(request,'Passwords are not matching')
            return redirect('register')
    return render(request,'main/register.html')

def loginPage(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=loginTable.objects.filter(username=username,password=password,type='user').exists()
        try:
            if user is not None:
                user_details=loginTable.objects.get(username=username,password=password)
                user_name=user_details.username
                type=user_details.type
                if type=='user':
                    request.session['username']=user_name
                    return redirect('user_view')
                elif type=='admin':
                    request.session['username']=user_name
                    return redirect('admin_view')
                else:
                    messages.error(request,'Invalid username or password')
        except:
            messages.error(request,'Invalid Role!!')
    return render(request,'main/login.html')

def adminView(request):
    user_name=request.session['username']
    return render(request,'main/adminview.html',{'user_name':user_name})

def userView(request):
    user_name=request.session['username']
    return render(request,'main/userview.html',{'user_name':user_name})



