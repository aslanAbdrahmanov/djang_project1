from django.shortcuts import render

# Create your views here.
def blog (request):
    return render(request, 'blog.html')

def two_page(request):
    return render(request, 'two_page.html')