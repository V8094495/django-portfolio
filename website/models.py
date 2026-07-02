# Create your models here.

from django.db import models

#Skills

class Skill(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    level = models.CharField(max_length=50)
    description = models.TextField()

    def __str__(self):
        return self.name

#Experinces

class Experience(models.Model):
    company = models.CharField(max_length=100)
    job_title = models.CharField(max_length=100)
    start_date = models.CharField(max_length=50)
    end_date = models.CharField(max_length=50)
    responsibilities = models.TextField()
    achievements = models.TextField()
    technologies = models.TextField()

    def __str__(self):
        return f"{self.job_title} at {self.company}"

#Project

class Project(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    technologies = models.TextField()
    github_url = models.URLField(blank=True)
    live_demo_url = models.URLField(blank=True)
    completed_date = models.CharField(max_length=50, blank=True)
    featured = models.BooleanField(default=False)

    def __str__(self):
        return self.title

#Contact Message

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name