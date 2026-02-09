from django.urls import path
from . import views

urlpatterns = [
    path('',views.JuegoListView.as_view(),name='juego-list'),
    path('/<int:pk>',views.JuegoDetailView.as_view(),name='juego-detail'),
    path('crear/',views.JuegoCreateView.as_view(),name='crear-juego'),
    path('<int:pk>/editar/',views.JuegoUpdateView.as_view(),name='editar-juego'),
    path('<int:pk>/eliminar',views.JuegoDeleteView.as_view(),name='eliminar-juego'),
]