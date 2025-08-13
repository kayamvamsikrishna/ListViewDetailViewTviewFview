from django.shortcuts import render
from typing import Any
from app1.models import *
from app1.form import *
from django.views.generic import ListView,DetailView
from django.views.generic import TemplateView,FormView
from django.http import HttpResponse
# Create your views here.


#LISTVIEW - DETAILVIEW
class Schoollist(ListView):
    model=School
    context_object_name='schools'
    #queryset=School.objects.filter(sname='QSP') # HERE IF U WANT TO SEE ONLY SPECIFIC OBJECT ONLY
    #queryset=School.objects.all() # IF YOU WANT TO SEE ALL THE OBJECTS MEANS U CAN GO FOR ALL()
    #EXAMPLE LIKE QSP,JSP,PYSPD
    
    #ordering=['sname'] # BY USING ORDERING WE CAN INSERT OBJECTS INTO ALPHABETS OREDR
def wish(request,n):
    return HttpResponse(f'Hai {n} How are U')


class SchoolDetail(DetailView):
    model=School
    context_object_name='schoolobject'



#TVIEW 

class DataInsertByTv(TemplateView):
    template_name='DataInsertByTv.html'
    
    def get_context_data(self, **kwargs): 
        ECDO=super().get_context_data(**kwargs)
        ECDO['name']='PoojithaBangaram'
        ECDO['age']=22
        ECDO['ECFO']=CollegeForm()
        return ECDO

#FVIEW

    def post(self,request):
        CFDO=CollegeForm(request.POST)
        if CFDO.is_valid():
            CFDO.save()
            return HttpResponse('DataInsertByTV is done')
        else:
            return HttpResponse('DataInsertByTV not done')
        
class InsertDataByFv(FormView):
    template_name='InsertDataByFv.html'
    form_class=CollegeForm

    def form_valid(self,form):
        form.save()
        return HttpResponse('formview is done successfully')
