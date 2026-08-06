from django.db.models import Q
from django.shortcuts import render, redirect
from django.contrib import messages
from datetime import datetime
from myapp.models import Portfolio, Type, Service, Team, Murojaat

def index(request):  
    if request.method == "POST":
        ismi = request.POST.get('name', '').strip()
        mail = request.POST.get('email', '').strip()
        mavzu = request.POST.get('subject', '').strip()
        xabar = request.POST.get('message', '').strip()
        
        # ✅ Validation
        if ismi and mail and mavzu and xabar:
            Murojaat(name=ismi, mail=mail, title=mavzu, text=xabar, date=datetime.now()).save()
            messages.success(request, "✅ Xabaringiz yuborildi. Tez orada javob beramiz!")
            return redirect('home')
        else:
            messages.error(request, "❌ Barcha maydonlarni to'ldiring!")
    
    # Qidirish
    if 'soz' in request.POST:
        text = str(request.POST.get('soz')).strip()
        if text:
            qidirish = Q(nomi__startswith=text) | Q(company_name__startswith=text) | \
                       Q(date__startswith=text) | Q(url__startswith=text) | \
                       Q(malumot__startswith=text)
            works = Portfolio.objects.filter(qidirish)
        else:
            works = Portfolio.objects.all()
    else:
        works = Portfolio.objects.all()
    
    turlar = Type.objects.all()
    team_members = Team.objects.all()
    all_services = Service.objects.all()
    
    return render(request, 'myapp/index.html', {
        'works': works,
        'types': turlar,
        'team_members': team_members,
        'services': all_services
    })

def filter_index(request, id):
    works = Portfolio.objects.filter(type_id=id)
    turlar = Type.objects.all()
    return render(request, 'myapp/index.html', {'works': works, 'types': turlar})

def portfolio(request):
    return render(request, 'myapp/inner-page.html')

def portfolio_details(request):
    return render(request, 'myapp/portfolio-details.html')

def single_portfolio(request, id):
    work = Portfolio.objects.get(id=id)
    return render(request, 'myapp/portfolio-details.html', {"work": work})

def services(request):
    all_services = Service.objects.all()
    return render(request, 'myapp/services.html', {'services': all_services})

def team(request):
    team_members = Team.objects.all()
    return render(request, 'myapp/team.html', {'team_members': team_members})

def team_detail(request, id):
    member = Team.objects.get(id=id)
    skills = member.skills.all()
    return render(request, 'myapp/team-detail.html', {'member': member, 'skills': skills})