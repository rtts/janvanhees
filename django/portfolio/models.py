from django.db import models
from django.core.exceptions import ValidationError
from django.core.urlresolvers import reverse
from ckeditor.fields import RichTextField
from adminsortable.models import Sortable
from project.settings import MEDIA_ROOT

def iconpath(instance, filename):
    return '/'.join(['icons', instance.short_name, filename])
def photopath(instance, filename):
    return '/'.join([instance.project.short_name, filename])

class Category(Sortable):
    name = models.CharField(max_length=255)
    short_name = models.SlugField(unique=True)
    meta_title = models.CharField(max_length=255, help_text='This will also be the page title', blank=True)
    meta_keywords = models.TextField(blank=True)
    meta_description = models.TextField(blank=True)
    visible = models.BooleanField(default=True)
    description = RichTextField(blank=True)
    sidebar = RichTextField(blank=True)

    def get_absolute_url(self):
        if self.short_name == 'welkom':
            return '/'
        else:
            return reverse('category', args=[self.short_name])

    def delete(self, *args, **kwargs):
        '''
        Prevent deletion of 'welkom' category
        '''
        if not self.short_name == 'welkom':
            super(Sortable, self).delete(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta(Sortable.Meta):
        verbose_name_plural = "categories"
        pass

class Project(Sortable):
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now=True)
    title = models.CharField(max_length=255)
    short_name = models.SlugField(unique=True)
    meta_title = models.CharField(max_length=255, help_text='This will also be the page title', blank=True)
    meta_keywords = models.TextField(blank=True, help_text='These will be appended to the category keywords')
    meta_description = models.TextField(blank=True)
    icon = models.ImageField(upload_to=iconpath, blank=True)
    categories = models.ManyToManyField("Category", blank=True, related_name="projects")
    description = RichTextField(blank=True)

    def get_absolute_url(self):
        return reverse('project', args=[self.short_name])

    def __str__(self):
        return self.title

    class Meta(Sortable.Meta):
        pass

class Photo(Sortable):
    source = models.ImageField(upload_to=photopath)
    caption = models.CharField(max_length=255, blank=True)
    project = models.ForeignKey('Project', related_name='photos')
    def __str__(self):
        return self.source.url
