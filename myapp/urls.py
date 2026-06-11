from django.urls import path 
from.import views

urlpatterns=[
    path('',views.dashboard,name='dashboard'),
    path('home',views.home,name='home'),
    path('table',views.table,name='table'),
    path('create',views.create,name='create'),
    path('table1',views.table1,name='table1'),
    path('create1',views.create1,name='create1'),
    path('edit/<int:id>/',views.edit,name='edit'),
    path('delete/<int:id>/',views.delete,name='delete'),
    path('view/<int:id>/',views.view,name='view'),
    path('edit1/<int:id>/',views.edit1,name='edit1'),
    path('delete1/<int:id>/',views.delete1,name='delete1'),
    path('view1/<int:id>/',views.view1,name='view1'),
 ]
            