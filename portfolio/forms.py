from django import forms
from django.core.exceptions import ValidationError
from django.contrib import admin
from django.db.models.fields.related import ManyToManyRel
from django.contrib.admin.widgets import RelatedFieldWidgetWrapper
from portfolio.models import Category, Project

class CategoryForm(forms.ModelForm):

    def clean_short_name(self):
        if self.instance.short_name == 'welkom' and self.cleaned_data['short_name'] != 'welkom':
            raise ValidationError("You're not allowed to rename the 'welkom' page")
        else:
            return self.cleaned_data['short_name']

    # Most of the following is courtesy of
    # http://www.lasolution.be/blog/related-manytomanyfield-django-admin-site.html

    # projects = forms.ModelMultipleChoiceField(Project.objects.all(), required=False)

    # def __init__(self, *args, **kwargs):
    #     super(CategoryForm, self).__init__(*args, **kwargs)
    #     if self.instance.pk:
    #         self.initial['projects'] = self.instance.projects.values_list('pk', flat=True)

    #         # The following results in the "+ button", however it triggers a 400 error...
    #         rel = ManyToManyRel(Project)
    #         self.fields['projects'].widget = RelatedFieldWidgetWrapper(self.fields['projects'].widget, rel, admin.site)

    # def save(self, *args, **kwargs):
    #     instance = super(CategoryForm, self).save(*args, **kwargs)
    #     if instance.pk:
    #         for project in instance.projects.all():
    #             if project not in self.cleaned_data['projects']:
    #                 instance.projects.remove(project)
    #         for project in self.cleaned_data['projects']:
    #             if project not in instance.projects.all():
    #                 instance.projects.add(project)
    #     return instance
