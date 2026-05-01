from django.contrib import admin
from .models import Material, Thread, Post

# Реєстрація Матеріалів
@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ('title', 'material_type', 'uploaded_by', 'created_at')

# Реєстрація Тем форуму
@admin.register(Thread)
class ThreadAdmin(admin.ModelAdmin):
    # Було 'crated_at' (помилка), треба 'created_at'
    list_display = ('title', 'author', 'created_at') 
    
    # Помилка E126: search_fields має бути кортежем (з комою в кінці!)
    search_fields = ('title',) 

# Реєстрація Повідомлень
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # Помилка E108: у моделі Post немає поля 'title', там є 'content'
    # Також виправляємо 'crated_ad' на 'created_at'
    list_display = ('author', 'thread', 'created_at')