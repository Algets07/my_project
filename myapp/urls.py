from django.urls import path
from myapp import views

urlpatterns = [
    path('',views.index_page,name='index'),
    path('logout/',views.logout_page,name='logout'),
    path('signup/',views.signup_page,name='signup'),
    path('login/',views.login_page,name='login'),
    path('upload/', views.upload_book_view, name='upload_book'),
    path('library/', views.library_view, name='library'),
    path('book/<int:book_id>/', views.book_detail_view, name='book_detail'),
    path('dashboard/', views.user_dashboard, name='dashboard'),
    path('profile/', views.user_profile, name='profile'),
    path('about/', views.about_page, name='about'),
    path('faqs/', views.faqs_page, name='faqs'),
    path('home/', views.home_page, name='home'),





]