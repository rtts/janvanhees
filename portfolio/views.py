from django.shortcuts import render, redirect, get_object_or_404
from portfolio.models import *

def homepage(request):
    categories = Category.objects.filter(visible=True)
    elements = HomepageElement.objects.all()
    welkom = get_object_or_404(Category, order=1)
    return render(request, 'homepage.html', {
        'welkom': welkom,
        'elements': elements,
        'categories': categories,
    })

def category(request, short_name=None):
    if short_name:
        category = get_object_or_404(Category, short_name=short_name)
    else:
        category = get_object_or_404(Category, order=1)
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
        category = Category.objects.get(short_name=request.GET.get('categorie'))
    except Category.DoesNotExist:
        category = Category.objects.get(order=1)
    projects = category.projects.all()
    categories = Category.objects.filter(visible=True)
    return render(request, 'project.html', {
        'project': project,
        'category': category,
        'projects': projects,
        'categories': categories,
    })
