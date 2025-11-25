from django.conf.urls import include, url
from django.contrib import admin
from django.conf.urls.static import static
from blog.views import *

urlpatterns = [
    url(r'^admin/', include(admin.site.urls)),
    url(r'^index/', index),
    url(r'^ueditor/', include("DjangoUeditor.urls")),
    ############ url(r'^search/', include('haystack.urls')),
    url(r'^search/', PostSearchView.as_view()),#重写search视图
    url(r'', include('blog.urls')),
    url(r'^user/', include('users.urls')),
    url(r'^$^', index),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
