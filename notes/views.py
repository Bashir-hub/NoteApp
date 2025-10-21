from django.shortcuts import render
from .models import Notes

from django.views.generic import ListView, DetailView, CreateView, UpdateView,DeleteView
from . forms import NotesForm

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponseRedirect


# Create your views here.
class NotesDeleteView(LoginRequiredMixin, DeleteView):
    model = Notes
    success_url = '/smart/notes/'
    template_name = 'notes/notes_delete.html'

    def get_queryset(self):
        return self.request.user.notes.all()


class NotesUpdateView(LoginRequiredMixin, UpdateView):
    model = Notes
    success_url = '/smart/notes/'
    form_class = NotesForm

    def get_queryset(self):
        return self.request.user.notes.all()


class NotesCreateView(LoginRequiredMixin, CreateView):
    model = Notes
    form_class = NotesForm
    #fields = ['title', 'text']
    success_url = '/smart/notes/'

    def form_valid(self, form):
        note = form.save(commit=False)
        note.user = self.request.user
        note.save()
        self.object = note
        return HttpResponseRedirect(self.get_success_url())


class NoteListView(LoginRequiredMixin, ListView):
    model = Notes
    context_object_name = 'notes'
    login_url = '/login'

    def get_queryset(self):
        return self.request.user.notes.all()

class NotesDetailView(LoginRequiredMixin, DetailView):
    model = Notes
    context_object_name = 'note'
    login_url = '/login'

    def get_queryset(self):
        return self.request.user.notes.all()


#def detail(request, pk):
 #   note = Notes.objects.get(pk=pk)
  #  return render(request,'notes/note_detail.html', {'note: note'})
