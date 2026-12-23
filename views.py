from django.shortcuts import render

posts = [
    {
        "id": 1,
        "title": "Python Programming",
        "content": "Python is a simple and powerful programming language."
    },
    {
        "id": 2,
        "title": "Web Development",
        "content": "Web development is used to create websites."
    },
    {
        "id": 3,
        "title": "Django Framework",
        "content": "Django is a Python framework used for web development."
    }
]

def blog_home(request):
    return render(request, 'blogpage.html', {'posts': posts})