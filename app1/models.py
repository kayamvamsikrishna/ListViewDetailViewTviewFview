from django.db import models
from django.urls import reverse
# Create your models here.
#LISTVIEW-DETAILVIEW
class School(models.Model):
    sname=models.CharField(max_length=100)
    sprincipal=models.CharField(max_length=100)
    sloc=models.CharField(max_length=100)

    def __str__(self):
        return self.sname
    
    def get_absolute_url(self):
        return reverse('detail',kwargs={'pk':self.pk})

class Student(models.Model):
    stname=models.CharField(max_length=100)
    stage=models.IntegerField()
    sname=models.ForeignKey(School,on_delete=models.CASCADE,related_name='Students')


#TVIEW-FVIEW
class College(models.Model):
    cname=models.CharField(max_length=100)
    cprincipal=models.CharField(max_length=100)
    cloc=models.CharField(max_length=100)


'''
python mange.py shell
from app1.models import School, Student

School.objects.create(sname='QSP', sprincipal='John Doe', sloc='Bangalore')
school = School.objects.get(pk=1)

# Create a student linked to that school
Student.objects.create(stname='Alice', stage=20, sname=school)
Student.objects.create(stname='Bob', stage=21, sname=school)



School.objects.create(sname='VK', sprincipal='VAMSKRISHNA', sloc='Bangalore')
school = School.objects.get(pk=2)

# Create a student linked to that school
Student.objects.create(stname='PoojithaBangaram', stage=22, sname=school)
Student.objects.create(stname='KingMakerDragon', stage=25, sname=school)



http://127.0.0.1:8000/1/ #school1 school1's students details
http://127.0.0.1:8000/2/ #school2 school2's students details



'''