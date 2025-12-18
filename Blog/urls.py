from django.urls import path
from .views import Bloglistview, BlogDetaiLView

urlpatterns = [
    path('', Bloglistview.as_view(), name='blog_list_view'),
    path('blogs/<int:pk>/', BlogDetaiLView.as_view(), name='blog_detail')
]