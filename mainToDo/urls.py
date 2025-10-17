from django.urls import path
from .views import *

urlpatterns = [
    path('', ToDoList.as_view()),
    path('create/', CreateToDo.as_view()),
    path('<int:pk>/', ToDoDetail.as_view()),
    path('delete/<int:pk>/', DeleteToDo.as_view()),
    path('register/', RegisterView.as_view()),

]
