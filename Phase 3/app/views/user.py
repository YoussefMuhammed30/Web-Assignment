from django.shortcuts import render, redirect

def teacherAfterLogin(request):
  if not request.user.is_authenticated:
    return redirect('login')
  
  return render(request, 'teacherAfterLogin.html')