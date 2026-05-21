from django.shortcuts import render
from blog.models import Post


def posts_view(request):
    posts = Post.objects.all().order_by('titulo', 'id', 'data_publicacao', 'autor', 'categoria_id', 'conteudo')
    return render(request, 'posts_html', {'posts': posts})

def categorias_view(request):
    categorias = Post.objects.all().order_by('id', 'nome_categoria')
    return render(request, 'categorias_html', {'categorias': categorias})

