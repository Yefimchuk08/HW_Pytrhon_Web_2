from django.shortcuts import render
from .models import Category

def show_categories(request):
    categories = Category.objects.all()
    return render(request, "categories.html", {"categories": categories})

def create_category_page(request):
    return render(request, "create_category.html")
