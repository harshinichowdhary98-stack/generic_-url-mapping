from django.shortcuts import render
from django.http import HttpResponse
def head(request):
    return HttpResponse("<h1> vice captain")



