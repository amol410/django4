from django.shortcuts import render

# Create your views here.
def cornflour(request):
    return render(request, 'cornflour.html')

def carrot(request):
    return render(request, 'carrot.html')