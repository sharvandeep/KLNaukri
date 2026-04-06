from django.urls import path
from . import views

urlpatterns = [
    path('', views.adminapphomepage, name='adminapphomepage')
]
urlpatterns = [
    path('',views.adminapphomepage,name='adminapphomepage'),
    path('printer/',views.printer,name='printer'),
    path('timetable/',views.timetable,name='timetable'),
    path('signup/',views.signup,name='signup'),
    path('weather1/',views.weather1,name='weather1'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]