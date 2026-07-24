from django . shortcuts import render,redirect
from django.contrib.auth.models import User

from todo import models
from todo.models import TODOOO
 
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required




def signup(request):
    if request.method=='POST':
        fnm=request.POST.get('fnm')
        emailid=request.POST.get('email')
        pwd=request.POST.get('pwd')
        print(fnm,emailid,pwd)

        my_user=User.objects.create_user(fnm,emailid,pwd)
        # User.objects.create_user(username=fnm, email=emailid, password=pwd)
        my_user.save()
        return redirect('/loginn')
    return render(request,'signup.html')



def loginn(request):
    if request.method=='POST':
        fnm=request.POST.get('username')
        pwd=request.POST.get('password')
        print(fnm,pwd)

        userr=authenticate(request,username=fnm,password=pwd)
        if userr is not None:
            login (request,userr)
            return redirect('todopage')
        else:
            return redirect('/loginn')

    return render(request,'loginn.html')


@login_required
def todopage(request):
    if request.method=='POST':
        title=request.POST.get('title')
        print(request.POST)
        if(title):
            obj=models.TODOOO(title=title,user=request.user)
            obj.save()
            # return render('todopage')
        
        res=models.TODOOO.objects.filter(user=request.user).order_by('-created_at')
        total_tasks = res.count()
        print("Total:", total_tasks)

        return render(request, 'todo.html', {
        'res': res,
        'total_tasks': total_tasks
    })
        

    res = models.TODOOO.objects.filter(user=request.user).order_by('-created_at')      
    return render(request,'todo.html',{'res':res})   



def edit_todo(request,srno):
    if request.method=='POST':
        title=request.POST.get('title')
        print(request.POST)
        if(title):
            obj=models.TODOOO.objects.get(srno=srno)
            obj.title = title
            obj.save()
            user=request.user
            
            return redirect('todopage')
            # return render(request, 'todo.html', {'obj': obj})
        
    
    obj= models.TODOOO.objects.get(srno=srno)    
    return render(request,'edit_todo.html',{'obj':obj})


def delete_todo(request,srno):
    obj= models.TODOOO.objects.get(srno=srno)   
    obj.delete()
    return redirect('/todopage') 
