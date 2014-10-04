from django.db import models
from ckeditor.fields import RichTextField
from adminsortable.models import Sortable
from project.settings import MEDIA_ROOT

def iconpath(instance, filename):
    return '/'.join([MEDIA_ROOT, instance.short_name, filename])
def photopath(instance, filename):
    return '/'.join([MEDIA_ROOT, instance.project.short_name, filename])

class Category(Sortable):
    name = models.CharField(max_length=255)
    short_name = models.SlugField(unique=True)
    description = RichTextField(blank=True)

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
    icon = models.ImageField(upload_to=iconpath, blank=True)
    categories = models.ManyToManyField("Category", blank=True, related_name="projects")
    description = RichTextField(blank=True)

    def __str__(self):
        return self.title
    class Meta(Sortable.Meta):
        pass

class Photo(Sortable):
    source = models.ImageField(upload_to=photopath)
    caption = models.CharField(max_length=255, blank=True)
    project = models.ForeignKey('Project')
    def __str__(self):
        return self.source.url
