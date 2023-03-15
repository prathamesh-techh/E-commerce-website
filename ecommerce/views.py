from math import ceil
from django.shortcuts import render
from ecommerce.models import Contact, Product
from django.contrib import messages
# Create your views here.
def index(request):
    allProds = []
    catprods = Product.objects.values('category','id')
    cats={item['category'] for item in catprods}
    for cat in cats:
        prod = Product.objects.filter(category=cat)
        n=len(prod)
        nslides = n //4 + ceil((n /4)- (n // 4))
        allProds.append([prod, range(1, nslides), nslides])
    params = {'allProds': allProds}
    return render(request,"ecommerce/index.html",params)

def about(request):
    return render(request,"ecommerce/about.html")

def contact(request):
    if request.method == "POST":
        fname=request.POST['c_fname']
        lname=request.POST['c_lname']
        email=request.POST['c_email']
        subject=request.POST['c_subject']
        message=request.POST['c_message']
        myquery = Contact(fname=fname,lname=lname,email=email,subject=subject,message=message)
        if len(fname)<2 or len(lname)<2 or len(email)<5 or len(subject)<10 or len(message)<4:
            messages.warning(request,"Your message has not been delivered! , please check your detail and try again ")
        else:
            myquery.save()
            messages.success(request,"Your message has been send successfully! , we will get back to you soon...")

    return render(request,"ecommerce/contact.html")

def cart(request):
    return render(request,"ecommerce/cart.html")
