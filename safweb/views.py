from django.shortcuts import render

from safweb.models import  * 

# Create your views here.
def index(request):
    team=Team.objects.all().order_by('id')[:4]
    event = Events.objects.all().order_by('-id')[:4]
    blog = Blog.objects.all().order_by('-id')[:4]
    project = Projects.objects.all()
    return render(request ,'index.html',{'team':team,'event':event,'blog':blog,'project':project})

def about(request):
    team=Team.objects.all().order_by('id')[:4]
    event = Events.objects.all().order_by('-id')[:4]
    blog = Blog.objects.all().order_by('-id')[:4]
    return render(request, 'about.html',{'team':team,'event':event,'blog':blog})

def casestudy(request):
    team=Team.objects.all().order_by('id')[:4]
    event = Events.objects.all().order_by('-id')[:4]
    blog = Blog.objects.all().order_by('-id')[:4]
    case = CaseStudy.objects.all()
    return render(request, 'case.html',{'team':team,'event':event,'blog':blog,'case':case})


def blog(request):
    team=Team.objects.all().order_by('id')[:4]
    event = Events.objects.all().order_by('-id')[:4]
    blog = Blog.objects.all().order_by('-id')[:4]
    blog = Blog.objects.all()
    return render(request,'blog-grid.html',{'team':team,'event':event,'blog':blog})

def contact(request):
    team=Team.objects.all().order_by('id')[:4]
    event = Events.objects.all().order_by('-id')[:4]
    blog = Blog.objects.all().order_by('-id')[:4]
    return render(request,'contact.html',{'team':team,'event':event,'blog':blog})

def eventdetails(request, id):
    id = id
    events = Events.objects.filter(pk=id)
    team=Team.objects.all().order_by('id')[:4]
    event = Events.objects.all().order_by('-id')[:4]
    blog = Blog.objects.all().order_by('-id')[:4]
    return render(request,'events-details.html',{'team':team,'event':event,'blog':blog,'events':events})


    
def eventslist(request):
    team=Team.objects.all().order_by('id')[:4]
    event = Events.objects.all()
    blog = Blog.objects.all().order_by('-id')[:4]
    case =CaseStudy.objects.all()
    return render(request,'events-list.html',{'team':team,'event':event,'blog':blog,'case':case})

def gallery(request):
    team=Team.objects.all().order_by('id')[:4]
    event = Events.objects.all().order_by('-id')[:4]
    blog = Blog.objects.all().order_by('-id')[:4]
    gallery = Gallery.objects.all()
    print(gallery)
    for a in gallery:
        print(a.title)
        print(a.picture.url)
    return render(request,'gallery.html',{'team':team,'event':event,'blog':blog,'gallery':gallery})

def team(request):
    team=Team.objects.all()
    event = Events.objects.all().order_by('-id')[:4]
    blog = Blog.objects.all().order_by('-id')[:4]
    return render(request,'team.html',{'team':team,'event':event,'blog':blog})


def strategic(request):
    team=StrategicPillars.objects.all()
    event = Events.objects.all().order_by('-id')[:4]
    return render(request, 'blog-standard.html',{'team':team,'event':event})