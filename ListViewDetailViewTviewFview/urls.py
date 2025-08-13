"""
URL configuration for ListViewDetailViewTviewFview project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,re_path
from app1.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
#detail & list view
    path('Schoollist/',Schoollist.as_view(),name='Schoollist'),
    path('wish/<n>/',wish,name='wish'),
    re_path('(?P<pk>\d+)/',SchoolDetail.as_view(),name='detail'),
#f & t view
    path('directhtmlpage/',TemplateView.as_view(template_name='directhtmlpage.html'),name='directhtmlpage'),
    path('DataInsertByTv/',DataInsertByTv.as_view(),name='DataInsertByTv'),
    path('InsertDataByFv/',InsertDataByFv.as_view(),name='InsertDataByFv'),


]



















'''
Django URL pattern using a regular expression (regex) to capture a parameter from the URL and pass it to the view.
1. re_path(...)
This is a Django function used to define a URL using a regular expression.
It's similar to path() function, but more flexible for complex patterns.

2. '(?P<pk>\d+)/'
This is a regex pattern:
(?P<pk>\d+) is a named capturing group:
?P<pk> gives the captured value the name pk (primary key).
\d+ matches one or more digits (i.e. an integer).
/ expects a trailing slash in the URL.
So this pattern matches URLs like:
swift
/123/
/42/
And it captures the number as pk, e.g. pk=123.

3. SchoolDetail.as_view()
This is a class-based view.
SchoolDetail is presumably a view that displays the details of a single school.
.as_view() converts the class into a callable view function.

4. name='detail'
Gives this URL pattern a name (detail) so you can refer to it elsewhere, e.g. in templates:
{% url 'detail' pk=school.id %}

This URL pattern matches URLs like /1/, /2/, etc., captures the number as pk, and routes it to the SchoolDetail class-based view. It is named detail so you can easily reverse-resolve it in code or templates.
Let me know if you want a version using the simpler path() instead of re_path().

kvk
'''