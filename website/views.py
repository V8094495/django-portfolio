from django.shortcuts import render

from .models import Skill, Experience, Project

def home(request):
    return render(request, "home.html")


def about(request):
    return render(request, "about.html")

def skills(request):
    skills = Skill.objects.all()

    return render(request, "skills.html", {
        "skills": skills

  })

def experience(request):
    experience = experience.objects.all()

    return render(request, "experience.html", {
        "experience": experience
    })

def projects(request):
    projects = Project.objects.all()

    return render(request, "projects.html", {
        "projects": projects
    })