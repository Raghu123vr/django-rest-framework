from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter

router=DefaultRouter()
router.register('vvemployee',views.employeeviewset,basename='vvemployee' )#non pk and pk

router.register('vemployees',views.vmemplo )

urlpatterns = [
    path('st/',views.studentview),
    path('st/<int:pk>/',views.studpk),
    path('employee/',views.employee.as_view()),
    path('employee/<int:pk>/',views.employeedetail.as_view()),
    path('emplo/',views.emp.as_view()),#mixins
    path('employees/<int:pk>/',views.emppk.as_view()),
    path('gemplo/',views.Gemployee.as_view()),#generics
    path('gemployees/<int:pk>/',views.Gemployeedetail.as_view()),
    path('',include(router.urls)),#viewset,modelset
    path('blogs/',views.blogsview.as_view()),
    path('comments/',views.commentview.as_view()),
    path('blogs/<int:pk>/',views.blogdetail.as_view()),
    path('comments/<int:pk>/',views.comentdetail.as_view()),

]