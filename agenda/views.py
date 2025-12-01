from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Evento
from .forms import EventoForm

def lista_eventos(request):
    busca=request.GET.get('q')
    eventos=Evento.objects.filter(ativo=True)
    if busca:
        eventos=eventos.filter(titulo__icontains=busca)
    return render(request,'eventos.html',{'eventos':eventos})

def detalhe_evento(request,id):
    evento=get_object_or_404(Evento,id=id)
    return render(request,'detalhe_evento.html',{'evento':evento})

@login_required
def criar_evento(request):
    if request.method=='POST':
        form=EventoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_eventos')
    else:
        form=EventoForm()
    return render(request,'criar_evento.html',{'form':form})
