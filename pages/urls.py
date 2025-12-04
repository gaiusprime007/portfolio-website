from django.urls import path
from .views import HomePageView, ResumePageView, ProjectsPageView, ContactPageView, ReviewsPageView

urlpatterns = [
    path('home/', HomePageView.as_view(), name='homepage'),
    path('resume/', ResumePageView.as_view(), name='resume'),
    path('projects/', ProjectsPageView.as_view(), name='projects'),
    path('contact/', ContactPageView.as_view(), name='contact'),
    path('reviews/', ReviewsPageView.as_view(), name='reviews'),
]