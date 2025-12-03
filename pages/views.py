from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import TemplateView


# Create your views here.
class HomePageView(TemplateView):
    template_name = 'homepage.html'
    
class ResumePageView(TemplateView):
    template_name = 'resume.html'
    
class ProjectsPageView(TemplateView):
    template_name = 'projects.html'
    
class ContactPageView(TemplateView):
    template_name = 'contact.html'
    
class ReviewsPageView(TemplateView):
    template_name = 'reviews.html'
