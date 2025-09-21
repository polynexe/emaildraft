from django.urls import path
from . import views

urlpatterns = [
    path('inbox/', views.inbox_view, name='inbox'),
    path('fetch-emails/', views.fetch_emails_and_save_to_db, name='fetch_emails'),
    path('emaildetail<int:email_id>/', views.EmailDetailView, name='email_detail',)
]