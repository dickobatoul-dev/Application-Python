from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Category, Article

# Customisation de l'affichage des catégories dans l'admin
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    # Colonnes affichées dans la liste
    list_display = ("name", "slug")
    # Champs cliquables qui ouvrent le formulaire de modification
    list_display_links = ("name",)
    # Champs utilisés pour la recherche
    search_fields = ("name",)
    # Pré-remplissage du slug à partir du nom
    prepopulated_fields = {"slug": ("name",)}


# Customisation de l'affichage des articles dans l'admin
@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "is_published", "created_at")
    list_filter = ("is_published", "category")      # Filtres à droite
    search_fields = ("title", "content")
    list_editable = ("is_published",)               # Modifiable directement dans la liste
    prepopulated_fields = {"slug": ("title",)}      # Slug auto à partir du titre
    date_hierarchy = "created_at"                   # Navigation par date
    ordering = ("-created_at",)

