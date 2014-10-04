from django.contrib import admin
from django.utils.html import strip_tags
from adminsortable.admin import SortableAdmin
from portfolio.models import Category, Project, Photo
from portfolio.forms import CategoryForm

def projects(category):
    return ', '.join(category.projects.values_list('short_name', flat=True))
def categories(project):
    return ', '.join(project.categories.values_list('name', flat=True))
def description(thing):
    return strip_tags(thing.description)

class PhotoInline(admin.TabularInline):
    model = Photo
    extra = 0

class CategoryAdmin(SortableAdmin):
    form = CategoryForm
    fields = ('name', 'short_name', 'projects', 'description')
    prepopulated_fields = {"short_name": ("name",)}
    list_display = ('name', projects, description)
    list_display_links = ('name',)

class ProjectAdmin(SortableAdmin):
    prepopulated_fields = {"short_name": ("title",)}
    list_display = ('title', 'short_name', categories, description)
    list_display_links = ('title',)
    list_filter = ('categories',)
    ordering = ['order']
    inlines = [PhotoInline]

admin.site.register(Category, CategoryAdmin)
admin.site.register(Project, ProjectAdmin)

# hide the following from admin:
from django.contrib.auth.models import User, Group
admin.site.unregister(User)
admin.site.unregister(Group)
admin.site.disable_action('delete_selected')
