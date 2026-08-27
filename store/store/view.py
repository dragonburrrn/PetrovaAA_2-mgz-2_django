from django.http import HttpResponse

def main_page(request):
    return HttpResponse("main page")


def product(request, id, color):
    resp = f'Product id: {id}, color: {color} '
    return HttpResponse(resp)

def category(request, lang):
    resp = f'Language: {lang}'
    return HttpResponse(resp)