from django.shortcuts import render
from django.views.generic import ListView,CreateView,DetailView,UpdateView,DeleteView
from .models import PerfilUsuario,Review
from .forms import ReviewForm,PerfilUsuarioForm
from django.urls import reverse_lazy
from django.contrib import messages
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.mixins import LoginRequiredMixin,UserPassesTestMixin
# Create your views here.

class ReviewListView(ListView):
    model = Review
    context_object_name = 'reviews'
    template_name = 'reviews/reviews_list.html'
    paginate_by = 10

    def get_queryset(self):
        return Review.objects.all().select_related('juego','usuario')

class ReviewCreateView(CreateView,LoginRequiredMixin):
    model = Review
    form_class = ReviewForm
    template_name = 'reviews/reviews_form.html'
    success_url = reverse_lazy('reviews:reviews_list')

    def form_valid(self, form):
        form.instance.usuario = self.request.user
        messages.success(self.request, 'Reseña creada correctamente')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['modo'] = 'crear'
        return context

class ReviewUpdateView(UpdateView,LoginRequiredMixin,UserPassesTestMixin):
    model = Review
    form_class = ReviewForm
    template_name = 'reviews/reviews_form.html'
    success_url = reverse_lazy('reviews:reviews_list')

    def test_func(self):
        review = self.get_object()
        return self.request.user == review.usuario

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['modo'] = 'editar'
        return context

    def form_valid(self, form):
        messages.success(self.request,"Reseña actualizada correctamente")
        return super().form_valid(form)

class ReviewDeleteView(DeleteView,LoginRequiredMixin,UserPassesTestMixin):
    model = Review
    template_name = 'reviews/reviews_confirm_delete.html'
    success_url = reverse_lazy('reviews:reviews_list')
    context_object_name = 'review'

    def test_func(self):
        review = self.get_object()
        return self.request.user == review.usuario

    def delete(self, request, *args, **kwargs):
        review = self.get_object()
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request,f"Reseña de : {review.usuario.username} para el juego: {review.juego.titulo} borrada correctamente.")
        return response

class PerfilUsuarioDetailView(DetailView):
    model = PerfilUsuario
    template_name = 'reviews/perfil_detail.html'
    context_object_name = 'perfil'

    def get_object(self):
        user = get_object_or_404(User,pk = self.kwargs['pk'])
        perfil, created = PerfilUsuario.objects.get_or_create(user = user)
        return perfil

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['reseñas_usuario'] = self.object.user.reviews.all().select_related('juego')
        return context

class PerfilUsuarioUpdateView(UpdateView,LoginRequiredMixin,UserPassesTestMixin):
    model = PerfilUsuario
    form_class = PerfilUsuarioForm
    template_name = 'reviews/perfil_form.html'

    def test_func(self):
        perfil = self.get_object()
        return self.request.user == perfil.usuario

    def get_object(self):
        perfil, created = PerfilUsuario.objects.get_or_create(user = self.request.user)
        return perfil

    def get_success_url(self):
        return  reverse_lazy('reviews:perfil_detail',kwargs={'pk':self.object.pk})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['modo'] = 'editar'
        return context

    def form_valid(self, form):
        messages.success(self.request,"Perfil de usuario actualizada correctamente")
        return super().form_valid(form)