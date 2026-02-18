from django.shortcuts import render

# Create your views here.

def index(request):
    # This looks for Elimubora/templates/Elimubora/index.html
    # We pass an empty dictionary {} for context if no data is needed yet
    return render(request, 'index.html')

def base(request):
    # Usually, 'base.html' isn't viewed directly by a URL.
    # It is used by other templates (like index.html) via {% extends %}.
    # But if you want a direct link to it for testing:
    return render(request, 'base.html')