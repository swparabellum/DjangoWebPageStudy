from django.shortcuts import render
from world.forms import UserListForm

# Create your views here.

def home(request):
    return render(request, 'home.html')

def add_user(request):
    if request.method == 'POST':
        form = UserListForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/') #추후 성공 페이지로 이동하게 할것.
    else:
        form = UserListForm()
    return render(request, 'add_user.html')