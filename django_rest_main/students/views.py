from django.shortcuts import render
from django.http import HttpResponse,JsonResponse

def students(request):
    studentlist = 239494
    return HttpResponse(studentlist)

# Create your views here.
