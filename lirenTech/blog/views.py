from django.shortcuts import render
from django.http import JsonResponse
from haystack.query import SearchQuerySet

from .models import *
from .forms import *
from django.views.decorators.cache import cache_page
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404
from datetime import datetime
from django.core.paginator import Paginator
from users.models import Users

from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
# Create your views here.

@cache_page(0)
# @method_decorator(never_cache, name='dispatch')
def index(request):
    p_list=Post.objects.all()
    # 对文章进行分页
    p=Paginator(p_list,4)
    page=request.GET.get('page')
    if not page:
        page=1
    p_list=p.page(page)
    cont={
        "p_list":p_list,
    }
    return render(request,"index.html",context=cont)

from haystack.generic_views import SearchView


class PostSearchView(SearchView):
    template_name = 'search/search.html'

    def get_context_data(self, **kwargs):
        # 1. 调用父类方法，获取包含搜索结果的上下文
        cont = super(PostSearchView, self).get_context_data(**kwargs)

        # 2. 从上下文获取分页对象（Haystack自动生成）
        #    Haystack 的 SearchView 会将分页后的搜索结果放在 cont['page_obj'] 或 cont['page'] 中。

        # 3. 🚨 关键修复：将分页对象赋值给模板期望的 'page' 键 🚨
        #    假设你的模板是用 {{ page.object_list }} 来循环结果的
        if 'page_obj' in cont:
            cont["page"] = cont['page_obj']
        elif 'page' in cont:
            # 如果 Haystack 旧版本直接使用 'page'
            # 这里是冗余的，但保留安全
            pass
        else:
            # Fallback 方案
            cont["page"] = cont

        return cont

def detail(request):
    id_ = request.GET.get("id")
    detail_post = get_object_or_404(Post, pk=id_)
    h_p = Post.objects.all().order_by("-look")[:5]
    context = {
        "detail_post": detail_post,
        "h_p": h_p,
    }
    return render(request,"blog/detail.html",context=context)

@csrf_exempt
def write(request):
    if request.method == 'POST':
        username=request.POST.get("username")
        title = request.POST.get("title")
        tags=request.POST.get("tags")#<class 'str'>
        # #处理tags字符串，分割成列表
        tag_names = tags.split(',')

        tags_to_add = []
        for tag_name in tag_names:
            tag_name = tag_name.strip()  # 去除空格
            tag, created = Tag.objects.get_or_create(name=tag_name)  # 获取或创建对应的Tag实例
            tags_to_add.append(tag)


        # 将处理好的Tag实例关联到Article实例
        category=request.POST.get("category")#<class 'str'>
        content=request.POST.get("content")
        img=request.FILES.get("img")
        zan=request.POST.get("zan")
        look=request.POST.get("look")
        adv=request.POST.get("adv")
        author=Users.objects.get(username=username)
        category=Category.objects.get(category_name=category)
        pub_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print('img:',img)
        if img == None:
            img='./hash.jpg'
        try:
            post=Post.objects.create(author=author,title=title,content=content,img=img,
                      category=category,pub_time=pub_time,
                      modify_time=pub_time,zan=zan,look=look,adv=adv)
            post.tags.add(*tags_to_add)
            # post=Post()
            post.save()
            a=1
        except Exception as e:
            return JsonResponse({'error':5,"errmsg":f'{e}'})

        return JsonResponse({'error': 200,'errmsg':'发布成功','url':'/' })
    postform=PostForm()
    cont={
        'postform': postform
    }
    return render(request,"blog/write.html",context=cont)

def interest(request):
    p_list = Post.objects.filter(category=3)
    # 对文章进行分页
    p = Paginator(p_list, 4)
    page = request.GET.get('page')
    if not page:
        page = 1
    p_list = p.page(page)
    cont = {
        "p_list": p_list,
    }
    return render(request,"blog/interest.html",context=cont)

def car(request):
    p_list = Post.objects.filter(category=1)
    # 对文章进行分页
    p = Paginator(p_list, 4)
    page = request.GET.get('page')
    if not page:
        page = 1
    p_list = p.page(page)
    cont = {
        "p_list": p_list,
    }
    return render(request,"blog/car.html",context=cont)

def available(request):
    p_list = Post.objects.filter(category=4)
    # 对文章进行分页
    p = Paginator(p_list, 4)
    page = request.GET.get('page')
    if not page:
        page = 1
    p_list = p.page(page)
    cont = {
        "p_list": p_list,
    }
    return render(request,"blog/available.html",context=cont)

def deliver(request):
    p_list = Post.objects.filter(category=2)
    # 对文章进行分页
    p = Paginator(p_list, 4)
    page = request.GET.get('page')
    if not page:
        page = 1
    p_list = p.page(page)
    cont = {
        "p_list": p_list,
    }
    return render(request,"blog/deliver.html",context=cont)