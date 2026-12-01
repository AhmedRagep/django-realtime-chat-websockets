from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Message


def signup(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect('index')
    return render(request,'registration/signup.html', {'form':form})


@login_required
def index(request):
    if request.method == 'POST':
        name = request.POST['room'].strip().replace(' ', '-')
        return redirect('room',room=name)
    return render(request,'chat/index.html')

@login_required
def room(request, room):
    last = Message.objects.filter(room=room).select_related('user').order_by('-created')[:50]
    return render(request,'chat/room.html', {'room':room, 'history':list(last)[::-1]})
    