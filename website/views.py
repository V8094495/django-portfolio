from django.shortcuts import render

from .models import Skill, Experience, Project,ContactMessage
from .forms import ContactForm

#Home

def home(request):
    featured_projects = Project.objects.all()[:3]

    return render(request, "home.html", {
        "featured_projects": featured_projects,
    })

def about(request):
    return render(request, "about.html")

#Request

def contact(request):

    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            ContactMessage.objects.create(
                name=form.cleaned_data["name"],
                email=form.cleaned_data["email"],
                message=form.cleaned_data["message"]
            )

            return render(request, "contact.html", {
                "form": ContactForm(),
                "success": True
            })

    else:
        form = ContactForm()

    return render(request, "contact.html", {
        "form": form
    })

#Skills

def skills(request):
    skills = Skill.objects.all()

    return render(request, "skills.html", {
        "skills": skills

  })

#Experience

def experience(request):
    experiences = Experience.objects.all()

    return render(request, "experience.html", {
        "experiences": experiences
    })

#Project

def projects(request):
    projects = Project.objects.all()

    return render(request, "projects.html", {
        "projects": projects
    })

#Assistant 

def assistant(request):
    answer = ""

    if request.method == "POST":
        question = request.POST.get("question", "").lower()

        if "skill" in question or "python" in question or "django" in question:
            answer = "Kamran has skills in Python, Django, SQL, backend development, software implementation and AI-focused solutions."

        elif "experience" in question or "work" in question or "job" in question:
            answer = "Kamran has experience as an Associate Implementation Consultant at Lanshore Ltd and as Co-Founder & ICT Lead at Bridge Learning Centre."

        elif "project" in question:
            answer = "Kamran has built projects including a Django portfolio website, machine learning prediction model and courier delivery mobile application."

        else:
            answer = "I can answer questions about Kamran's skills, projects and professional experience."

    return render(request, "assistant.html", {
        "answer": answer
    })