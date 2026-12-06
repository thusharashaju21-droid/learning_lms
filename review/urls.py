
from django.urls import path

from review.views import ReviewListView
from review.views import ReviewCreateView
from review.views import ReviewRetrieveUpdateDeleteView

urlpatterns = [

    # route to review listing
    path("review/all/",ReviewListView.as_view()),

    # route to creating review
    path("course/<int:pk>/review/",ReviewCreateView.as_view()),

    # route to retrieve,update,delete review
    path("review/<int:pk>/",ReviewRetrieveUpdateDeleteView.as_view()),
]