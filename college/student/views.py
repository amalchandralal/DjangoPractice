from django.shortcuts import render,redirect
from .forms import studentForm
# Create your views here.
def student_register(request):
    if request.method == 'POST':
        form = studentForm(request.POST)
        if form.is_valid():
            
            return redirect('sucess')
    else:
        form = studentForm()   
    return render(request,'register.html',{
        'form' : form
    })
    
    
def sucess(request):
    return render(request,'sucess.html',{
    })