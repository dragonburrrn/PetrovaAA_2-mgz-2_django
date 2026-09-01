from django.shortcuts import render, redirect
from django import forms
from .models import Review

MENU = {
    "главная": "/",
    "о блоге": "/about",
    "страница поста": "/post",
    "отзывы": "/reviews",
}


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['full_name', 'email', 'text']

def reviews_page(request):
    title = "Книга отзывов"
    approved_reviews = Review.objects.filter(is_approved=True)

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('thanks')
    else:
        form = ReviewForm()

    context = {
        'title': title,
        'menu': MENU,
        'reviews': approved_reviews,
        'form': form,
    }
    return render(request, 'reviews.html', context)

def thanks_page(request):
    title = "Спасибо за отзыв!"
    return render(request, 'thanks.html', {
        'title': title,
        'menu': MENU,
    })