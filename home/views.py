from django.shortcuts import render
from django.http import HttpResponse

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView, CreateView


from django.contrib.auth.views import LoginView,LogoutView
from django.contrib.auth.forms import UserCreationForm

from django.contrib.auth import logout
from django.shortcuts import redirect
from django.views import View




# Create your views here.

class SignupView(CreateView):
    form_class = UserCreationForm
    template_name = 'home/register.html'
    success_url = 'login/'

    def get(self, request, *args, **kwargs):
        if self.request.user.is_authenticated:
            return redirect('note.list')
        return super().get(request, *args, **kwargs)

class LoginInterfaceView(LoginView):
    template_name = 'home/login.html'

class LogoutInterfaceView(View):
     template_name = 'home/logout.html'

     def get(self, request, *args, **kwargs):
        logout(request)
        return render(request, self.template_name)

class HomeView(TemplateView):
    template_name = 'home/welcome.html'


