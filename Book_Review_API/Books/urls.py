from django.urls import path
from .views import BookListView, BookDetailView, ReviewListView,RegisterView,ReviewDetailView,ChangePasswordView


urlpatterns = [
    path('api/books/', BookListView.as_view()),
    path('api/books/<int:id>/', BookDetailView.as_view()),
    path('api/books/<int:book_id>/reviews/', ReviewListView.as_view()),
    path('api/register/', RegisterView.as_view()),
    path('api/reviews/<int:id>/', ReviewDetailView.as_view()),
    path('api/change-password/', ChangePasswordView.as_view()),
]