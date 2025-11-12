from django.contrib import admin

from .models import Course, Rating

@admin.register(Course)
class AdminCouse(admin.ModelAdmin):
    list_display = ('title', 'created', 'updated', 'activated', 'url')

@admin.register(Rating)
class AdminRating(admin.ModelAdmin):
    list_display = ('course', 'name', 'email', 'description', 'rating', 'created', 'updated', 'activated')