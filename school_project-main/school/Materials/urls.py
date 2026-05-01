from django.urls import path
from .views import ThreadListView, ThreadDetailView, PostCreateView

urlpatterns = [
    path('forum/', ThreadListView.as_view(), name='thread_list'),
    path('forum/<int:pk>/', ThreadDetailView.as_view(), name='thread_detail'),
    path('forum/<int:pk>/reply/', PostCreateView.as_view(), name='post_create'),
]