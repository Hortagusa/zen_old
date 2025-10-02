from django.contrib import admin

from first_app.models import About, Category, SinglePost

# Register your models here.
admin.site.register(About)
admin.site.register(Category)
admin.site.register(SinglePost)