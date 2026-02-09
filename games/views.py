from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from .models import Juego
from .forms import JuegoForm
from django.db.models import Avg

# Create your views here.
class JuegoListView(ListView):
    model = Juego
    context_object_name = "juegos"
    template_name = 'games/games_list.html'
    paginate_by = 12

class JuegoDetailView(DetailView):
    model = Juego
    template_name = 'games/games_detail.html'
    context_object_name = 'juego'


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['reviews'] = self.object.reviews.all().select_related('usuario')
        punctuation_avg = self.object.reviews.aggregate(Avg('puntuacion'))['puntuacion__avg']
        context ['puntuacion_promedio'] = round(punctuation_avg, 1) if punctuation_avg else None
        context ['total_reseñas'] = self.object.reviews.count()
        return context

class JuegoCreateView(CreateView):
    model = Juego
    form_class = JuegoForm
    template_name = 'games/games_form.html'
    success_url = reverse_lazy('games:juego-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['modo'] = 'crear'
        return context

    def form_valid(self, form):
        messages.success(self.request, 'Juego creado correctamente.')
        return super().form_valid(form)



class JuegoUpdateView(UpdateView):
    model = Juego
    form_class = JuegoForm
    template_name = 'games/games_form.html'
    success_url = reverse_lazy('games:juego-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['modo'] = 'editar'
        return context

    def form_valid(self, form):
        messages.success(self.request, 'Juego actualizado correctamente.')
        return super().form_valid(form)

class JuegoDeleteView(DeleteView):
    model = Juego
    template_name = 'games/games_comfirm_delete.html'
    success_url = reverse_lazy('games:juego-list')
    context_object_name = 'juego'

    def delete(self, request, *args, **kwargs):
        juego = self.get_object()
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f'Juego {juego.titulo} eliminado.')
        return response