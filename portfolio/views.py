from django.shortcuts import render, get_object_or_404
from .models import Project


def home(request):
    """Homepage: name, photo, intro, skills."""
    context = {
        'name': 'Shuvonkar',
        'intro': (
            "I'm a developer learning Python, Django, and web development, "
            "with a background working on payroll systems and reporting tools."
        ),
        'skills': ['Python', 'Django', 'PHP', 'MySQL', 'SQL', 'HTML/CSS', 'Git'],
    }
    return render(request, 'portfolio/home.html', context)


def about(request):
    return render(request, 'portfolio/about.html')


def project_list(request):
    projects = Project.objects.all()
    return render(request, 'portfolio/projects.html', {'projects': projects})


def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    return render(request, 'portfolio/project_detail.html', {'project': project})
