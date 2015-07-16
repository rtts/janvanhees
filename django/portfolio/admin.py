from django.contrib import admin
from django.contrib import messages
from django.utils.html import strip_tags
from django.utils.text import Truncator
from django.shortcuts import redirect
from django.utils.safestring import mark_safe
from adminsortable.admin import SortableAdmin
from portfolio.models import Category, Project, Photo
from portfolio.forms import CategoryForm

def projects(category):
    return ', '.join(category.projects.values_list('short_name', flat=True))
def categories(project):
    return ', '.join(project.categories.values_list('name', flat=True))
def description(thing):
    return Truncator(strip_tags(thing.description)).words(50)
def visible(prj):
    if prj.icon:
        return mark_safe('<img src="/static/admin/img/icon-yes.gif" alt="True">')
    else:
        return mark_safe('<img src="/static/admin/img/icon-no.gif" alt="True">')

class PhotoInline(admin.TabularInline):
    model = Photo
    extra = 0

class FunkySaveAdmin(SortableAdmin):
    '''
    Redirects to admin when clicking the first save button,
    redirects to new object on site when clicking the second
    '''
    def response_add(self, request, obj, post_url_continue=None):
        if '_save' in request.POST:
            return redirect(obj.get_absolute_url())
        else:
            return super(FunkySaveAdmin, self).response_add(request, obj, post_url_continue)

    def response_change(self, request, obj):
        if '_save' in request.POST:
            return redirect(obj.get_absolute_url())
        else:
            return super(FunkySaveAdmin, self).response_change(request, obj)

class CategoryAdmin(FunkySaveAdmin):
    save_on_top = True
    view_on_site = False
    form = CategoryForm
    fields = ('name', 'short_name', 'meta_title', 'meta_keywords', 'meta_description', 'visible', 'projects', 'description', 'sidebar')
    prepopulated_fields = {"short_name": ("name",)}
    list_display = ('visible', 'name', projects, description)
    list_display_links = ('name',)

    def has_delete_permission(self, request, obj=None):
        if obj and obj.short_name == 'welkom':
            return False
        else:
            return True

class ProjectAdmin(FunkySaveAdmin):
    save_on_top = True
    view_on_site = False
    prepopulated_fields = {"short_name": ("title",)}
    list_display = (visible, 'title', 'short_name', categories, description)
    list_display_links = ('title',)
    list_filter = ('categories',)
    ordering = ['order']
    inlines = [PhotoInline]
    def to_field_allowed(self, request, to_field):
        return True

admin.site.register(Category, CategoryAdmin)
admin.site.register(Project, ProjectAdmin)

# hide the following from admin:
from django.contrib.auth.models import User, Group
admin.site.unregister(User)
admin.site.unregister(Group)
admin.site.disable_action('delete_selected')
