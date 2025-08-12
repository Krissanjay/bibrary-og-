from django.contrib import messages, auth
from django.contrib.auth import logout
from django.contrib.auth.models import User
from django.core.paginator import Paginator, EmptyPage
from django.db.models import Q
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.urls import reverse

# Create your views here.
from .models import Book, Author, loginTable, UserProfile
from .forms import AuthorForm,BookForm
from django.shortcuts import get_object_or_404

# def createBook(request):
#     books=Book.objects.all()
#
#     if request.method=='POST':
#         title=request.POST.get('title')
#         price=request.POST.get('price')
#
#         book=Book(title=title,price=price)
#         book.save()
#     return render(request,'book.html',{'books':books})
def listBook(request):
    books=Book.objects.all()

    paginator=Paginator(books,4)
    page_number=request.GET.get('page')

    try:
        page=paginator.get_page(page_number)
    except EmptyPage:
        page=paginator.page(page_number.num_pages)

    return render(request,'listbook.html',{'books':books,'page':page})

def detailsview(request,book_id):
    book=Book.objects.get(id=book_id)
    return render(request,'detailedview.html',{'book':book})

# def UpdateBook(request,book_id):
#     book=Book.objects.get(id=book_id)
#     if request.method=='POST':
#         title=request.POST.get('title')
#         price=request.POST.get('price')
#         book.title=title
#         book.price=price
#         book.save()
#         return redirect('/')
#     return render(request,'update.html',{'book':book})
def delete(request,book_id):
    book=Book.objects.get(id=book_id)
    if request.method=='POST':
        book.delete()
        return redirect('listbook')
    return render(request,'delete.html',{'book':book})


def createBook(request):
    books=Book.objects.all()
    if request.method=="POST":
        form=BookForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('listbook')
    else:
        form=BookForm()
        return render(request,'book.html',{'form':form,'books':books})

def CreateAuthor(request):


    if request.method=='POST':
        form=AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listbook')
    else:
        form=AuthorForm()
    return render(request,'author.html',{'form':form})

def UpdateBook(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    if request.method == "POST":
        form = BookForm(request.POST,request.FILES,instance=book)
        if form.is_valid():
            form.save()
            return redirect('list')  # or your page name
    else:
        form = BookForm(instance=book)

    return render(request, 'update.html', {'form': form, 'book': book})

# def UpdateAuthor(request,author_id):
#     author=get_object_or_404(Author, id=author_id)
#     if request.method=='POST':
#         form=AuthorForm(request.POST,instance=author)
#         if form.is_valid():
#             form.save()
#             return redirect('/')
#     else:
#         form=AuthorForm(instance=author)
#     return render(request,'author_update.html',{'form':form,'author':author})

def index(request):
    return render(request,'base.html')

def search_by_book(request):
    query=None
    books=None
    if 'q' in request.GET:
        query=request.GET.get('q')
        # books=Book.objects.filter(title__icontains=query) | Book.objects.filter(author__name__icontains=query)
        books = Book.objects.filter(Q(title__icontains=query) | Q(author__name__icontains=query))
    else:
        books=[]
    context={'books':books}
    return render(request,'search_book.html',context)

# def register(request):
#     if request.method=="POST":
#         username=request.POST.get('username')
#         first_name = request.POST.get('first_name')
#         last_name = request.POST.get('last_name')
#         email = request.POST.get('email')
#         password = request.POST.get('password')
#         cpassword = request.POST.get('password1')
#         if password==cpassword:
#             if User.objects.filter(username=username).exists():
#                 messages.info(request,"This username is taken!!")
#                 return redirect('register')
#             elif User.objects.filter(email=email).exists():
#                 messages.info(request,"This email is taken!!")
#                 return redirect('register')
#             else:
#                 user=User.objects.create_user(username=username,first_name=first_name,last_name=last_name,email=email,password=password)
#                 user.save()
#             return redirect('login')
#         else:
#             messages.info(request,'Password is not matching!!')
#             return redirect('register')
#     return render(request,'register.html')
#
# def loginUser(request):
#     if request.method=="POST":
#         username=request.POST.get('username')
#         password=request.POST.get('password')
#         user=auth.authenticate(username=username,password=password)
#         if user is not None:
#             auth.login(request,user)
#
#             return redirect(reverse('list'),args=[username])
#         else:
#             messages.info(request,"Please provide correct details!!")
#             return redirect('login')
#     return render(request,'login.html')
#
# def logOut(request):
#     logout(request)
#     return redirect('login')

def userRegistration(request):
    login_table=loginTable()
    userprofile=UserProfile()

    if request.method=='POST':
        userprofile.username=request.POST['username']
        userprofile.password = request.POST['password']
        userprofile.password2 = request.POST['password1']

        login_table.username = request.POST['username']
        login_table.password = request.POST['password']
        login_table.password2 = request.POST['password1']
        login_table.type='user'


        if request.POST['password'] == request.POST['password1']:
            login_table.save()
            userprofile.save()
            messages.info(request,"Registration success!")
            return redirect('login')
        else:
            messages.info(request,"Password no matching!")
            return redirect('register')
    return render(request,'register.html')

def login_page(request):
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
                    return redirect('list')
            else:
                messages.error(request,'invalid password or username ')
        except:
            messages.error(request,'invalid roll')
    return render(request,'login.html')


def admin_view(request):
    user_name=request.session['username']
    return render(request,'adminview.html',{'user_name':user_name})

def user_view(request):
    user_name = request.session['username']
    return render(request,'userview.html',{'user_name':user_name})

def logout_view(request):
    logout(request)
    return redirect('login')

def UserlistBook(request):
    books=Book.objects.all()

    paginator=Paginator(books,4)
    page_number=request.GET.get('page')

    try:
        page=paginator.get_page(page_number)
    except EmptyPage:
        page=paginator.page(page_number.num_pages)

    return render(request,'userlistbook.html',{'books':books,'page':page})

def userdetailsview(request,book_id):
    book=Book.objects.get(id=book_id)
    return render(request,'user/userdetailsview.html',{'book':book})


