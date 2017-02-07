from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls import include, url
from django.contrib import admin
import ckeditor_uploader.urls
import portfolio.views

urlpatterns = [
    url(r'^$',                   portfolio.views.category, name='homepage'),
    url(r'^nieuwehomepage/$',    portfolio.views.homepage),
    url(r'^admin/',              include(admin.site.urls)),
    url(r'^ckeditor/',           include(ckeditor_uploader.urls)),
    url(r'^([^/]+)/$',           portfolio.views.category, name='category'),
    url(r'^projecten/([^/]+)/$', portfolio.views.project, name='project'),
    ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
