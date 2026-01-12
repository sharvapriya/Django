from django.contrib import admin
from . models import first_table
from . models import Review,Tag

# Register your models here.
admin.site.register(first_table)
admin.site.register(Review)
admin.site.register(Tag)