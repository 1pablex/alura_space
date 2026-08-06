from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse
from galeria.models import Fotografia


def index(request):
    fotografias = Fotografia.objects.order_by('-data_fotografia').filter(publicada=True)
    return render(request, 'galeria/index.html', {'cards': fotografias})

def imagem(request, fotografia_id):
    print("entrou na view")
    fotografia = get_object_or_404(Fotografia, pk=fotografia_id)
    return render(request, 'galeria/imagem.html', {'fotografia': fotografia})
