from django.shortcuts import render,redirect
from django.http import JsonResponse,HttpResponseForbidden,HttpResponse
from .models import *
from blog.models import Post
from django.views.decorators.csrf import csrf_exempt
import re
import hashlib
from .smtpQQemail import sendEmail
from lirenTech import settings
from django.views.generic import View

from alipay import AliPay

# Create your views here.

def index(request):
    username=request.session.get('username')
    p_list = Post.objects.filter(author__username=username)
    cont={
        'p_list':p_list
    }
    return render(request,"user/index.html",context=cont)

# @csrf_exempt
class Payment(View):
    def get(self,request):
        username = request.GET.get('username')
        # 创建支付宝支付对象
        alipay=AliPay(
            appid=settings.ALIPAY_APPID,
            app_notify_url=None,
            app_private_key_string=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'keys/app_private_key.pem')).read(),
            alipay_public_key_string=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'keys/alipay_public_key.pem')).read(),
            sign_type="RSA2",
            debug=settings.ALIPAY_DEBUG
        )
        # SDK 对象进行对接支付宝的支付接口，获取到支付登录页面
        order_string=alipay.api_alipay_trade_page_pay(
            out_trade_no=str(username),
            total_amount=str(1.01),
            subject="lirenTechvip",
            return_url=settings.ALIPAY_RETURN_URL,
        )
        # 响应登录支付宝的支付功能连接，用支付宝网关进行链接操作
        alipay_url=settings.ALIPAY_URL+order_string
        # return redirect(alipay_url)
        return JsonResponse({'error':200,'url':alipay_url})

class Payment_status(View):

    def get(self,request):
        query_dict=request.GET
        data=query_dict.dict()
        signature=data.pop('sign')

        alipay = AliPay(
            appid=settings.ALIPAY_APPID,
            app_notify_url=None,
            app_private_key_string=open(
                os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keys/app_private_key.pem')).read(),
            alipay_public_key_string=open(
                os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keys/alipay_public_key.pem')).read(),
            sign_type="RSA2",
            debug=settings.ALIPAY_DEBUG
        )
        success=alipay.verify(data,signature)
        if success:
            username=data.get('out_trade_no')
            user=Users.objects.get(username=username)
            user.vip=True
            user.save()
            return render(request,'user/index.html')
        else:
            return HttpResponseForbidden('非法请求闯入')



@csrf_exempt
def send_code(request):
    email=request.POST.get('email')
    emailCode=sendEmail(email)
    if emailCode:
        return JsonResponse({'error': 200, "errmsg": emailCode})
    else:
        return JsonResponse({'error': 1, "errmsg": '发送失败'})

@csrf_exempt
def check_username(request):
    # csrfmiddlewaretoken

    username=request.POST.get("username")
    user=Users.objects.filter(username=username)
    print(666)
    if user:
        return JsonResponse({'error': 1, "errmsg": "账号存在"})
    else:
        return JsonResponse({'error': 0, "errmsg": "账号不存在"})


@csrf_exempt
def register(request):
    if request.method=='GET':
        return render(request,"user/register.html")
    elif request.method=='POST':
        # csrfmiddlewaretoken = request.POST.get("csrfmiddlewaretoken")
        # print("register ", csrfmiddlewaretoken)

        a=1
        user=request.POST.get("user")
        pwd=request.POST.get("pwd")
        cpwd=request.POST.get("cpwd")
        email=request.POST.get("email")
        gender=request.POST.get("gender")
        head=request.FILES.get('head')
        if(head==None):
            head='default/user.png'
        if not all([user,pwd,cpwd,gender]):
            print(user,pwd,cpwd,gender)
            return JsonResponse({'error': 4, "errmsg": "参数错误"})
        if user.isdigit():
            return JsonResponse({'error':0,"errmsg":"账号不能为纯数字"})
        if not (3<len(user)<17):
            return JsonResponse({'error':1,"errmsg":"账号为4-16位字符组成"})
        if not re.match("[0-9a-zA-Z]{8,16}",pwd):
            return JsonResponse({'error':2,"errmsg":"密码为8-16位数字或字母组成"})
        if pwd!=cpwd:
            return JsonResponse({'error': 3, "errmsg": "2次输入的密码不一致"})
        user1=Users.objects.filter(username=user)
        if user1:
            return JsonResponse({'error': 5, "errmsg": "用户名已存在"})
        try:

            s=hashlib.sha1()
            s.update(pwd.encode('utf-8'))
            sha1_pwd=s.hexdigest()
            u=Users(username=user,password=sha1_pwd,gender=gender,head=head,email=email)
            u.save()
        except Exception as e:
            print(e)
            return JsonResponse({'error':5,"errmsg":'数据保存失败'})

    return JsonResponse({'error': 200,'errmsg':'注册成功','url':'/user/login/' })

# @csrf_exempt
def login(request):
    if request.method=='GET':
        return render(request,"user/login.html")
    else:
        csrfmiddlewaretoken=request.POST.get("csrfmiddlewaretoken")

        user=request.POST.get("user")
        password=request.POST.get("password")
        s = hashlib.sha1()
        s.update(password.encode('utf-8'))
        sha1_pwd = s.hexdigest()
        if not ([user,password]):
            return JsonResponse({'error':4,"errmsg":'参数错误'})
        user=Users.objects.filter(username=user).first()
        if not user:
            return JsonResponse({'error':5,"errmsg":'账号不存在'})
        if user.password!=sha1_pwd:
            return JsonResponse({'error':5,"errmsg":'密码错误'})

        request.session['username']=user.username
        request.session['head']=user.head.path
        # print(request.session.keys())
        return JsonResponse({'error':200,"errmsg":'登录成功','url':'/'})

def logout(request):
    if "username" in request.session.keys():
        del request.session['username']
    return redirect('/')



