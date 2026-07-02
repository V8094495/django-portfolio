from django.contrib import admin
from .models import Skill, Experience, Project, ContactMessage


admin.site.register(Skill)
admin.site.register(Experience)
admin.site.register(Project)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "created_at")
    search_fields = ("name", "email")
    ordering = ("-created_at",)