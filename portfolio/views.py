from django.shortcuts import render, redirect, get_object_or_404
from portfolio.models import *

def homepage(request):
    categories = Category.objects.filter(visible=True)
    elements = HomepageElement.objects.all()
    welkom = get_object_or_404(Category, short_name='welkom')
    return render(request, 'homepage.html', {
        'welkom': welkom,
        'elements': elements,
        'categories': categories,
    })

def category(request, name='welkom'):
    category = get_object_or_404(Category, short_name=name)
    projects = category.projects.all()
    categories = Category.objects.filter(visible=True)
    return render(request, 'category.html', {
        'category': category,
        'projects': projects,
        'categories': categories,
    })

def project(request, name):
    project = get_object_or_404(Project, short_name=name)
    try:
        category = Category.objects.get(short_name=request.GET.get('categorie', 'welkom'))
    except Category.DoesNotExist:
        category = Category.objects.get(short_name='welkom')
    projects = category.projects.all()
    categories = Category.objects.filter(visible=True)
    return render(request, 'project.html', {
        'project': project,
        'category': category,
        'projects': projects,
        'categories': categories,
    })
