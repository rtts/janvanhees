from django.db import models
from django.core.exceptions import ValidationError
from django.core.urlresolvers import reverse
from ckeditor.fields import RichTextField
from ckeditor_uploader.fields import RichTextUploadingField
from numberedmodel.models import NumberedModel
from embed_video.fields import EmbedVideoField
from project.settings import MEDIA_ROOT

def iconpath(instance, filename):
    return '/'.join(['icons', instance.short_name, filename])
def photopath(instance, filename):
    return '/'.join([instance.project.short_name, filename])

class Category(NumberedModel):
    order = models.PositiveIntegerField('positie')
    name = models.CharField('naam', max_length=255)
    short_name = models.SlugField('URL', unique=True)
    meta_title = models.CharField(max_length=255, blank=True)
    meta_keywords = models.TextField(blank=True)
    meta_description = models.TextField(blank=True)
    visible = models.BooleanField('zichtbaar', default=True)
    description = RichTextUploadingField('beschrijving', blank=True)
    sidebar = RichTextUploadingField('rechterkolom', blank=True)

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
            super(Category, self).delete(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'categorie'
        verbose_name_plural = 'categorieën'
        ordering = ['order']

class Project(NumberedModel):
    order = models.PositiveIntegerField('positie')
    created = models.DateTimeField('aangemaakt', auto_now_add=True)
    modified = models.DateTimeField('gewijzigd', auto_now=True)
    title = models.CharField('titel', max_length=255)
    short_name = models.SlugField('URL', unique=True)
    meta_title = models.CharField(max_length=255, blank=True)
    meta_keywords = models.TextField(blank=True)
    meta_description = models.TextField(blank=True)
    icon = models.ImageField('afbeelding', upload_to=iconpath, blank=True)
    categories = models.ManyToManyField('Category', blank=True, verbose_name='categorieën', related_name="projects")
    description = RichTextUploadingField('beschrijving', blank=True)

    def get_absolute_url(self):
        return reverse('project', args=[self.short_name])

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = 'projecten'
        ordering = ['order']

class Photo(NumberedModel):
    order = models.PositiveIntegerField('positie')
    source = models.ImageField('afbeelding', upload_to=photopath)
    caption = models.CharField('bijschrift', max_length=255, blank=True)
    project = models.ForeignKey('Project', related_name='photos')

    def number_with_respect_to(self):
        return self.project.photos.all()

    def __str__(self):
        return self.source.url

    class Meta:
        verbose_name = 'foto'
        verbose_name_plural = 'foto’s'
        ordering = ['order']

class HomepageElement(NumberedModel):
    order = models.PositiveIntegerField('positie', blank=True)
    image = models.ImageField('afbeelding', blank=True)
    video = EmbedVideoField(help_text='Plak hier een YouTube of Vimeo link', blank=True)
    url = models.URLField(blank=True)
    text = RichTextField('tekst', blank=True)

    def get_absolute_url(self):
        return '/nieuwehomepage/'

    def __str__(self):
        return 'Homepage element {}'.format(self.order)

    class Meta:
        ordering = ['order']
        verbose_name_plural = 'homepage elementen'
