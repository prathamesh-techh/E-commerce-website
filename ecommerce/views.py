from math import ceil
from django.conf import settings
from django.contrib import messages
from django.db.models import Count
from django.http import JsonResponse
from django.views.generic import View
from django.shortcuts import redirect, render
import razorpay
from ecommerce.forms import CustomerProfileForm
from ecommerce.models import Contact, OrderPlaced, Payment, Product, Customer, Cart
from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404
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

class CategoryView(View):
     def get(self, request, val):
         product = Product.objects.filter(category=val)
         title = Product.objects.filter(category=val).values('product_name').annotate(total=Count('product_name'))
         return render(request, "ecommerce/shop.html", locals())
     

class ProductDetail(View):
    def get(self,request,pk):
        product = Product.objects.get(pk=pk)
        return render(request,"ecommerce/product.html",locals())


class ProfileView(View):
     def get(self, request):
        form =CustomerProfileForm()
        return render(request,"ecommerce/profile.html",locals())
     def post(self, request):
         form =CustomerProfileForm(request.POST)
         if form.is_valid():
            user = request.user
            name = form.cleaned_data['name']
            locality = form.cleaned_data['locality']
            city = form.cleaned_data['city']
            mobile = form.cleaned_data['mobile']
            state = form.cleaned_data['state']
            zipcode = form.cleaned_data['zipcode']
            
            reg = Customer(user=user, name=name, locality=locality, mobile=mobile, city=city, state=state, zipcode=zipcode)
            reg.save()
            messages.success(request,"Profile saved Successfully ")
         else:
            messages.warning(request,"Invalid Data ")

         return render(request, "ecommerce/profile.html",locals())


def address(request):
     add = Customer.objects.filter(user=request.user)
     return render(request,"ecommerce/viewprofile.html", locals())
                                                       
class updateAddress(View):
    def get(self, request, pk):
        add =Customer.objects.get(pk=pk)
        form = CustomerProfileForm(instance=add)
        return render (request,"ecommerce/updateAddress.html",locals())
    def post(self, request,pk):
        form = CustomerProfileForm(request.POST)
        if form.is_valid():
            add = Customer.objects.get(pk=pk)
            add.name = form.cleaned_data['name']
            add.locality = form.cleaned_data['locality']
            add.city = form.cleaned_data['city']
            add.mobile = form.cleaned_data['mobile']
            add.state = form.cleaned_data['state']
            add.zipcode = form.cleaned_data['zipcode']
            add.save()
            messages.success(request,"Detail Updated Successfully ")
        return redirect('/address/')
    
def add_to_cart(request):
    user=request.user
    product_id=request.GET.get('product_id')
    product = Product.objects.get(id=product_id)
    Cart(user=user,product=product).save()
    return redirect("/cart/")

def cart(request):
    user=request.user
    cart = Cart.objects.filter(user=user)
    amount=0
    for p in cart:
        value =p.quantity*p.product.price
        amount=amount+value
        totalamount = amount +50
    return render(request,"ecommerce/cart.html",locals())



def plus_cart(request):
    if request.method == "GET":
        product_id = request.GET.get('product_id')
        cart_item = get_object_or_404(Cart, product_id=product_id, user=request.user)
        
        # Increment quantity
        cart_item.quantity += 1
        cart_item.save()

        # Recalculate amount and totalamount for updated cart
        cart = Cart.objects.filter(user=request.user)
        amount = sum(item.quantity * item.product.price for item in cart)
        totalamount = amount + 50

        data = {
            'quantity': cart_item.quantity,
            'amount': amount,
            'totalamount': totalamount
        }
        return JsonResponse(data)

def minus_cart(request):
    if request.method == "GET":
        product_id = request.GET.get('product_id')
        cart_item = get_object_or_404(Cart, product_id=product_id, user=request.user)
        
        # Decrement quantity if greater than 1
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()

        # Recalculate amount and totalamount for updated cart
        cart = Cart.objects.filter(user=request.user)
        amount = sum(item.quantity * item.product.price for item in cart)
        totalamount = amount + 50

        data = {
            'quantity': cart_item.quantity,
            'amount': amount,
            'totalamount': totalamount
        }
        return JsonResponse(data)

def remove_cart(request):
    if request.method =="GET":
        product_id=request.GET['product_id']
        c =Cart.objects.get(Q(product=product_id)& Q(user=request.user))
        c.delete()
        # c.save()
        user=request.user
        cart=Cart.objects.filter(user=user)
        amount=0
        for p in cart:
            value =p.quantity*p.product.price
            amount=amount+value
        totalamount = amount +50

        data={
            'amount':amount,
            'totalamount':totalamount

        }
        return JsonResponse(data)

class checkout(View):
    def get(self,request):
        user=request.user
        add=Customer.objects.filter(user=user)
        cart=Cart.objects.filter(user=user)
        amount=0
        for p in cart:
            value =p.quantity*p.product.price
            amount=amount+value
        totalamount = amount +50
        razoramount = int(totalamount *100)
        client = razorpay.Client(auth=(settings.RAZOR_KEY_ID, settings.RAZOR_KEY_SECRET))
        data = { "amount":razoramount,"currency":"INR","receipt":"order_receipt_18"}
        payment_response = client.order.create(data=data)
        order_id=payment_response['id']
        order_status = payment_response['status']
        if order_status == "created":
            payment = Payment(
                user=user,
                amount=totalamount,
                razorpay_order_id=order_id,
                razorpay_payment_status = order_status,
            )
            payment.save()

        return render(request,'ecommerce/checkout.html',locals())
    
def payment_done(request):
    order_id = request.GET.get('order_id')
    payment_id = request.GET.get('payment_id')
    cust_id = request.GET.get('cust_id')
    print(order_id)
    print(payment_id)
    print(cust_id)
    # print("payment_done:-id= ", order_id, " "-pid ", payment_id, "-cid-", cust_id)

    user = request.user
    # return redirect("orders")
    customer = Customer.objects.get(id=cust_id)
    # To update payment status and payment id
    payment = Payment.objects.get(razorpay_order_id=order_id)
    payment.paid = True
    payment.razorpay_payment_id = payment_id
    payment.save()
    # To save order details
    cart=Cart.objects.filter(user=user)
    for c in cart:
        OrderPlaced(user=user, customer=customer, product=c.product, quantity=c.quantity, payment=payment).save()
        c.delete()
    return redirect("orders")

def orders(request):
    order_placed=OrderPlaced.objects.filter(user=request.user)
    return render(request, "ecommerce/orders.html",locals())

