from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.utils.http import urlsafe_base64_decode,urlsafe_base64_encode
from django.template.loader import render_to_string
from django.views.generic import View
from .utils import TokenGenerator, generate_token
from django.utils.encoding import force_bytes, force_str, DjangoUnicodeDecodeError
from django.core.mail import EmailMessage
from django.conf import settings
from django.contrib.auth import authenticate,login,logout


# Create your views here.
def signup(request):
    if(request.method=="POST"):
        email=request.POST['email']
        name=request.POST['name']
        phone=request.POST['phone']
        pass1=request.POST['pass1']
        pass2=request.POST['pass2']
        print(pass1)
        print(pass2)
        if (pass1!=pass2):
            messages.warning(request,"Password is not matching")
            # HttpResponse("password not matched")
            print(pass1,pass2)
            return render(request,"authentication/signup.html")
        try:
            if User.objects.get(username=email):
                messages.warning(request,"Email Already Exists")
                return render(request,"authentication/signup.html")
        except:
            pass
        user = User.objects.create_user(email,email,pass2)
        user.is_active=False
        user.save()
        email_subject="Activate Your Account"
        message=render_to_string('authentication/activate.html',{
            'user':user,
            'domain':'127.0.0.1:8000',
            'uid': urlsafe_base64_encode(force_bytes(user.pk)),
            'token':generate_token.make_token(user)
        })

        email_message= EmailMessage(email_subject,message,settings.EMAIL_HOST_USER,[email])
        email_message.send()
        messages.success(request,"Activate Your Account by clicking the link in your Mail Account")
        return redirect('/authentication/signup/')
        # return HttpResponse("user Created",name)
    return render(request,"authentication/signup.html")

class ActivateAccountView(View):
    def get(self,request,uidb64,token):
        try:
            uid=force_str(urlsafe_base64_decode(uidb64))
            user=User.objects.get(pk=uid)
        except Exception as identifier:
            user=None
        if user is not None and generate_token.check_token(user,token):
            user.is_active=True
            user.save()
            messages.info(request,"Account activated successfully")
            return redirect('/authentication/handlelogin/')
        return render(request,'authentication/activatefail.html')

def handlelogin(request):
    if request.method == 'POST':
        username=request.POST['loginemail']
        userpassword=request.POST['loginpass']
        myuser=authenticate(username=username,password=userpassword)

        if myuser is not None:
            login(request,myuser)
            messages.success(request,"Login Successfully!")
            return render(request,'ecommerce/index.html')
        else:
            messages.warning(request,"Invalid Credentials")
            return redirect('/authentication/handlelogin/')
    return render(request,"authentication/login.html")

def handlelogout(request):
    logout(request)
    messages.success(request,"Successfully Logged Out")
    return redirect('/authentication/handlelogin/')