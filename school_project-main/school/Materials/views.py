from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Material, Thread, Post
from .models import Material

#Список матеріалів
class MaterialListView(ListView):
    model = Material
    template_name = 'materials/material_list.html'
    context_object_name = 'materials'
    ordering = ['-created_at']
    paginate_by = 5

#Сторінка одного матеріалу
class MaterialDetailView(DetailView):
    model = Material
    template_name = 'materials/material_detail.html'
    context_object_name = 'material'

#Завантаження матеріалу
class MaterialCreateView(LoginRequiredMixin, CreateView):
    model = Material
    template_name = 'materials/material_form.html'
    fields = ['title', 'description', 'file', 'link', 'youtube_url', 'material_type']
    success_url = reverse_lazy('material_list')

    def form_valid(self, form):
        form.instance.uploaded_by = self.request.user
        return super().form_valid(form)

class ThreadListView(ListView):
    model = Thread
    template_name = 'forum/thread_list.html'
    context_object_name = 'threads'
    ordering = ['-created_at']

# 2. Просмотр конкретной темы со всеми сообщениями
class ThreadDetailView(DetailView):
    model = Thread
    template_name = 'forum/thread_detail.html'
    context_object_name = 'thread'

    def get_context_data(self, **kwargs):
        # Добавляем сообщения в контекст, чтобы показать их на странице темы
        context = super().get_context_data(**kwargs)
        context['posts'] = self.object.posts.all().order_by('created_at')
        return context

# 3. Написание нового сообщения (ответа)
class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    template_name = 'forum/post_form.html'
    fields = ['content']

    def form_valid(self, form):
        # Автоматически привязываем автора и тему
        form.instance.author = self.request.user
        form.instance.thread_id = self.kwargs['pk']
        return super().form_valid(form)

    def get_success_url(self):
        # После отправки возвращаем юзера обратно в ту же тему
        return reverse_lazy('thread_detail', kwargs={'pk': self.kwargs['pk']})

