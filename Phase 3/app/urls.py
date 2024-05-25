from django.urls import path
from app.views import auth
from app.views import admin
from app.views import user

urlpatterns = [
    path('', auth.index, name='home'),
    path('login/', auth.user_login, name='login'),
    path('signup/', auth.user_signup, name='signup'),
    path('logout/', auth.user_logout, name='logout'),
    path('all-tasks/', admin.adminAllTasks, name='adminAllTasks'),
    path('add-task/', admin.add_task, name='add_task'),
    path('teacherAfterLogin/', user.teacherAfterLogin, name='teacherAfterLogin'),


]