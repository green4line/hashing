from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('secure/', views.secure_panel, name='secure_panel'),
    path('comparison/', views.comparison_view, name='comparison'),
    path('crack-hash-live/', views.crack_hash_live, name='crack_hash_live'),
    path('hash-collision/', views.hash_collision_view, name='hash_collision'),
    path('generate-collision-demo/', views.generate_collision_demo, name='generate_collision_demo'),
    path('hash-generator-live/', views.hash_generator_live_view, name='hash_generator_live'),
    path('hash-cracking-live/', views.hash_cracking_live_view, name='hash_cracking_live'),
    path('real-auth-simulation/', views.real_auth_simulation_view, name='real_auth_simulation'),
    path('login/', views.login_view, name='login'),
    path('secure-login/', views.secure_login_view, name='secure_login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('secure-dashboard/', views.secure_dashboard, name='secure_dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('hash-generator/', views.hash_generator, name='hash_generator'),
]

