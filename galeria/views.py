from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Plato
from django.shortcuts import get_object_or_404

def bienvenida(request):
    return render(request, 'galeria/bienvenida.html')

@login_required
def inicio(request):
    platos = Plato.objects.all()
    return render(request, 'galeria/inicio.html', {'platos': platos})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('inicio')
    else:
        form = UserCreationForm()
    return render(request, 'galeria/registro.html', {'form': form})


def detalle_plato(request, plato_id):
    plato = get_object_or_404(Plato, id=plato_id)
    return render(request, 'galeria/detalle_plato.html', {'plato': plato})