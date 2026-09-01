from django.http import HttpResponse
from django.shortcuts import render

MENU = {
    "главная": "/",
    "о блоге": "/about",
    "страница поста": "/post",
    "отзывы": "/reviews",
}

def main_page(request):
    title = "Мир животных"
    data = {"menu": MENU, "title": title}
    return render(request, "index.html", context=data)

def about_page(request):
    title = "О блоге"
    data = {"menu": MENU, "title": title}
    return render(request, "about.html", context=data)

def post_page(request):
    title = "Панды - милые создания"
    data = {"menu": MENU, "title": title}
    return render(request, "post.html", context=data)