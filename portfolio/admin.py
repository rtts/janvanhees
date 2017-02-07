from django.contrib import admin
from django.contrib import messages
from django.utils.html import strip_tags
from django.utils.text import Truncator
from django.shortcuts import redirect
from django.utils.safestring import mark_safe
from portfolio.models import *
from portfolio.forms import CategoryForm

def description(thing):
    return Truncator(strip_tags(thing.description)).words(50)
description.short_description = 'beschrijving'

class PhotoInline(admin.TabularInline):
    model = Photo
    extra = 0

class FunkySaveAdmin(admin.ModelAdmin):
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

@admin.register(HomepageElement)
class ElementAdmin(FunkySaveAdmin):
    save_on_top = True
    view_on_site = False

class CategoryAdmin(FunkySaveAdmin):
    save_on_top = True
    view_on_site = False
    form = CategoryForm
    fields = ('name', 'short_name', 'meta_title', 'meta_keywords', 'meta_description', 'visible', 'description', 'sidebar')
    prepopulated_fields = {"short_name": ("name",)}
    list_display = ('visible', 'name', 'show_projects', description)
    list_display_links = ('name',)

    def show_projects(self, category):
        return mark_safe(', '.join(['<a href="../project/{}/change/">{}</a>'.format(p.pk, p.title) for p in category.projects.all()]))
    show_projects.short_description = 'projecten'

    def has_delete_permission(self, request, obj=None):
        if obj and obj.short_name == 'welkom':
            return False
        else:
            return True

class ProjectAdmin(FunkySaveAdmin):
    save_on_top = True
    view_on_site = False
    prepopulated_fields = {"short_name": ("title",)}
    list_display = ('show_visible', 'title', 'short_name', 'show_categories', description)
    list_display_links = ('title',)
    list_filter = ('categories',)
    ordering = ['order']
    inlines = [PhotoInline]

    def show_visible(self, prj):
        if prj.icon:
            return mark_safe('<img src="/static/admin/img/icon-yes.svg" alt="True">')
        else:
            return mark_safe('<img src="/static/admin/img/icon-no.svg" alt="True">')
    show_visible.short_description = 'zichtbaar'

    def show_categories(self, project):
        return ', '.join(project.categories.values_list('name', flat=True))
    show_categories.short_description = 'categorieën'

    # I don't remember what this does
    # def to_field_allowed(self, request, to_field):
    #     return True

admin.site.register(Category, CategoryAdmin)
admin.site.register(Project, ProjectAdmin)

# hide the following from admin:
from django.contrib.auth.models import User, Group
admin.site.unregister(User)
admin.site.unregister(Group)
admin.site.disable_action('delete_selected')
