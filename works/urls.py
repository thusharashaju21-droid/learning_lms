
from django.urls import path

from works.views import TaskCreateView
from works.views import TaskRetrieveUpdateDeleteView

urlpatterns = [

    #creating tasks
    path("module/<int:pk>/task/",TaskCreateView.as_view()),

    #task retreive,update,delete 
    path("task/<int:pk>/",TaskRetrieveUpdateDeleteView.as_view()),
]