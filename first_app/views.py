from django.shortcuts import render, get_object_or_404

from first_app.models import About, Category, SinglePost

# Create your views here.
def index(request):
    return render(request, 'index.html')
def about(request):
    accAbout = About.objects.all()
    dict = {
        'accAbout': accAbout,
        'title': About
    }
    return render(request, 'about.html', context=dict)
def about_detail(request, pk):
    abouts = About.objects.all()
    about = get_object_or_404(About, pk=pk)
    dict = {
        'title': "About",
        'about': about,
        'abouts': abouts,
    }
    return render(request, "about_detail.html", context=dict)

def single_post(request):
    accSinglePost = SinglePost.objects.all()
    dict = {
        'accSinglePost': accSinglePost,
        'title': SinglePost
    }
    return render(request, 'single-post.html', context=dict)

def single_post_detail(request, pk):
    single_posts = SinglePost.objects.all()
    single_post = get_object_or_404(SinglePost, pk=pk)
    dict = {
        'title': "SinglePost",
        'single_post': single_post,
        'single_posts': single_posts,
    }
    return render(request, "single-post_detail.html", context=dict)

def category(request):
    accCategory = Category.objects.all()
    dict = {
        'accCategory': accCategory,
        'title': Category,
    }
    return render(request, 'category.html', context=dict)

def category_detail(request, pk):
    categorys = Category.objects.all()
    category = get_object_or_404(Category, pk=pk)
    dict = {
        'title': "Category",
        'category': category,
        'categorys': categorys,
    }
    return render(request, "category_detail.html", context=dict)

def contact(request):
    return render(request, 'contact.html')
