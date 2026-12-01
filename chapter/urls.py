
from django.urls import path

from chapter.views import LessonCreateView
from chapter.views import LessonRetrieveUpdateDeleteView

urlpatterns = [

    #creating lessons
    path("modules/<int:pk>/lessons/",LessonCreateView.as_view()),

    #retrieve,update,delete lessons
    path("lessons/<int:pk>/",LessonRetrieveUpdateDeleteView.as_view()),
]