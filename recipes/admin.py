from django.contrib import admin
from .models import Recipe, Bookmark, Like, Comment, Ingredient, Step

admin.site.register(Recipe)
admin.site.register(Bookmark)
admin.site.register(Like)
admin.site.register(Comment)
admin.site.register(Ingredient)
admin.site.register(Step)