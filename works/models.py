from django.db import models

from units.models import Modules

class Tasks(models.Model):

    task_number = models.PositiveIntegerField()

    module = models.ForeignKey(Modules,on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    description = models.TextField()

    files = models.FileField(upload_to="course_files",null=True)

    submission_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def save(self,*args,**kwargs):
    
        if not self.pk:
    
            last_task_object = Tasks.objects.filter(module=self.module).last()
    
            if last_task_object:
    
                self.task_number = last_task_object.task_number+1
    
            else:
    
                self.task_number = 1
            
            return super().save(*args,**kwargs)
        