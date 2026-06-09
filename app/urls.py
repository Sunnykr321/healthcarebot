from django.urls import path
from . import views

urlpatterns = [
    path('',                  views.login_view,       name='login'),
    path('register/',         views.register,          name='register'),
    path('logout/',           views.logout_view,       name='logout'),
    path('dashboard/',        views.dashboard,         name='dashboard'),
    path('profile/',          views.profile,           name='profile'),
    path('change-password/',  views.change_password,   name='change_password'),
    path('chat/',             views.chat,              name='chat'),
    path('bot-response/',     views.get_bot_response,  name='bot_response'),
    path('nearby/',           views.nearby,            name='nearby'),
    path('admin-login/',      views.admin_login,       name='admin_login'),
    path('admin-logout/',     views.admin_logout,      name='admin_logout'),
    path('admin-dashboard/',  views.admin_dashboard,   name='admin_dashboard'),
    path('manage-qa/',        views.manage_qa,         name='manage_qa'),
    path('train-model/',      views.train_model,       name='train_model'),
]