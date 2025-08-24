from django.shortcuts import render , redirect, get_object_or_404
from django.contrib import messages
from .models import *
from .forms import OrderForm
# Create your views here.

def Home(request):
    products = Products.objects.all()
    context = {
        'products':products
    }
    return render(request , 'pages/Home.html', context)

def Menu(request):
    products = Products.objects.all()
    context = {
        'products':products
    }
    return render(request , 'pages/Menu.html' , context)


def Order(request , product_id):
    product = Products.objects.get(id=product_id)  # جلب المنتج المطلوب
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)  # تأجيل الحفظ
            order.product = product  # ربط المنتج بالطلب
            order.save()  
            return redirect('thankyou', order_id=order.id)
        else:
            messages.error(request, 'something went wrong check your code')
    else:
        form = OrderForm()
    return render(request , 'pages/Order.html', {'form':form , 'product':product})

def Aboutus(request):
    return render(request , 'pages/Aboutus.html')

def Search(request):
    pro = Products.objects.all()
    if  'searchname' in request.GET :
        name = request.GET['searchname']
        if name:
            pro=pro.filter(name__icontains=name)
    context = {
        'pro':pro
    }
    return render(request , 'pages/search.html', context)

def thankyou(request, order_id):
    order= get_object_or_404(OrderO, id=order_id)
    context= {
        'order':order
    }
    return render(request, 'pages/thankyou.html', context)