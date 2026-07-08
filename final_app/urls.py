from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout, name='logout'),
    path('check_email/', views.check_email_ajax, name='check_email'),

    path('tree/new',views.create_tree,name='create_tree'),
    path('edit_tree/<int:tree_id>',views.edit_tree,name='edit_tree'),
    path('update_tree/<int:tree_id>',views.update_tree,name='update_tree'),
    path('delete_tree/<int:tree_id>',views.delete_tree,name='delete_tree'),
    path('tree_info/<int:tree_id>',views.tree_info,name='tree_info'),
    path('visit_tree/<int:tree_id>',views.visit_tree,name='visit_tree'),
    path('tree/zip/<int:zip_code>',views.trees_by_zip_code,name='trees_by_zip_code')
]