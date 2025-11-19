from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.http import FileResponse, Http404
from django.conf import settings
import os
from .models import Project

def home_view(request):
    """Home page showing all projects grouped by category"""
    ramachandran_projects = Project.objects.filter(category='ramachandran')
    jeyachandran_projects = Project.objects.filter(category='jeyachandran')
    
    context = {
        'ramachandran_projects': ramachandran_projects,
        'jeyachandran_projects': jeyachandran_projects,
        'total_projects': Project.objects.count(),
    }
    return render(request, 'portal/index.html', context)

def category_view(request, category):
    """Filter projects by category"""
    if category not in ['ramachandran', 'jeyachandran']:
        # If invalid category, redirect to home
        return home_view(request)
    
    projects = Project.objects.filter(category=category)
    category_display = 'Ramachandran' if category == 'ramachandran' else 'Jeyachandran'
    
    context = {
        'projects': projects,
        'category': category,
        'category_display': category_display,
    }
    return render(request, 'portal/category.html', context)

def search_view(request):
    """Search projects by name or description"""
    query = request.GET.get('q', '')
    projects = []
    
    if query:
        projects = Project.objects.filter(
            Q(name__icontains=query) | 
            Q(description__icontains=query)
        ).distinct()
    
    context = {
        'projects': projects,
        'query': query,
        'results_count': projects.count() if projects else 0,
    }
    return render(request, 'portal/search.html', context)

def favicon_view(request):
    """Serve the favicon"""
    favicon_path = os.path.join(settings.BASE_DIR, 'static', 'images', 'favicon.jpeg')
    if os.path.exists(favicon_path):
        return FileResponse(open(favicon_path, 'rb'), content_type='image/jpeg')
    else:
        raise Http404("Favicon not found")
