from django.shortcuts import render #default import that I met here
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django_ratelimit.decorators import ratelimit
# Create your views here.

def login_view(request):
    if request.method == 'POST':
        return HttpResponse("login attempted. ")
    return HttpResponse("login page. ")

@ratelimit(
    key='user_or_ip', # this will use user if the user is authenticated, else ip, dyg?
    rate=lambda g, r: '10/m' if r.user.is_authenticated else '5/m',
    methods='POST', #that is, limit only login attempts (hope the spelling is correct)
    block=True #gbawonyo, hahaha
)

def rate_limited_login(request):
    return login_view(request)

