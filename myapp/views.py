from django.shortcuts import render,redirect ,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import login,logout,authenticate
from .form import BookUploadForm ,ReviewForm
from .models import Book ,Review,profile
from django.db.models import Q

def index_page(request):
    return render(request,'index.html')

def signup_page(request):
    if request.method== "POST":
        username=request.POST.get('username')   
        password1=request.POST.get('password1')
        password2=request.POST.get('password2')



        users = User.objects.filter(username = username)

        if users.exists():
            messages.error(request,"user already exists")
        elif password1 != password2:
            messages.error(request,"passwords doesn't match ")
        else:
            users = User.objects.create_user(username=username,
                                            password=password1
                                            ) 

            login(request, users)
            return redirect('login')

    return render(request,'signup.html')

def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password1")

        try:
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                messages.error(request, "Enter the valid password")
                
        except User.DoesNotExist:
            messages.error(request, ' Username not found.')
    return render(request, 'login.html')





def logout_page(request):
    logout(request)
    return redirect('/')

def home_page(request):
    return render(request,'home.html')

@login_required
def upload_book_view(request):
    if request.method == 'POST':
        form = BookUploadForm(request.POST, request.FILES)
        if form.is_valid():
            book = form.save(commit=False)
            book.uploaded_by = request.user
            book.save()
            return redirect('library')
    else:
        form = BookUploadForm()
    return render(request, 'upload_book.html', {'form': form})


def library_view(request):
    query = request.GET.get('q')
    if query:
        books = Book.objects.filter(
            Q(title__icontains=query) | Q(author__icontains=query)
        ).order_by('-uploaded_at')
    else:
        books = Book.objects.all().order_by('-uploaded_at')
    
    return render(request, 'library.html', {
        'books': books,
        'query': query
    })



def book_detail_view(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    reviews = book.reviews.all().order_by('-created_at')

 
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.book = book
            review.save()
            return redirect('book_detail', book_id=book.id)
    else:
        form = ReviewForm()

    return render(request, 'book_detail.html', {
        'book': book,
        'reviews': reviews,
        'form': form
    })

@login_required
def user_dashboard(request):
    user_books = Book.objects.filter(uploaded_by=request.user).order_by('-uploaded_at')
    user_reviews = Review.objects.filter(user=request.user).order_by('-created_at')
    
    return render(request, 'dashboard.html', {
        'user_books': user_books,
        'user_reviews': user_reviews
    })

@login_required
def user_profile(request):
    uploaded_books = Book.objects.filter(uploaded_by=request.user)
    user_reviews = Review.objects.filter(user=request.user)
    profiles =profile.objects.all()
    if request.method =='POST':
        img = request.FILES['img']
        profile.objects.create(img=img)
        return redirect('profile')
    return render(request, 'profile.html', {
        'uploaded_books': uploaded_books,
        'user_reviews': user_reviews,
    })




def about_page(request):
    return render(request,'about.html')

def faqs_page(request):
    faqs = [
        {"question": "What is Smart Digital Library?", "answer": "Smart Digital Library is an innovative platform..."},
        {"question": "How do I register on the platform?", "answer": "You can easily register by visiting our Signup page..."},
        # Add more FAQs here...
    ]
    return render(request, "faqs.html", {"faqs": faqs})
