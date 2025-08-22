from django.shortcuts import render, get_object_or_404
from .models import Article

def article_list(request):
    articles = Article.objects.all().prefetch_related('scopes__tag')
    return render(request, 'news_site/article_list.html', {'articles': articles})

def article_detail(request, pk):
    article = get_object_or_404(Article.objects.prefetch_related('scopes__tag'), pk=pk)
    return render(request, 'news_site/article_detail.html', {'article': article})