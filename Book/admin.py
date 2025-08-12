from django.contrib import admin
from .models import Book,Author,loginTable,UserProfile
# Register your models here.
admin.site.register(Book)
admin.site.register(Author)
admin.site.register(loginTable)
admin.site.register(UserProfile)