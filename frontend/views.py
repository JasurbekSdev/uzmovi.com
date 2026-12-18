
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from django.utils.http import url_has_allowed_host_and_scheme
from django.http import Http404
from .models import (
    Story,
    Movies,
    Product,
    Categoriya,
    Janri,
    Yili,
    Mamlakat,
)


def register(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Ro'yxatdan o'tdingiz.")
            return redirect('/')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            next_url = request.GET.get('next')
            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)
            return redirect('home')
    else:
        form = AuthenticationForm(request)

    return render(request, 'login.html', {'form': form})


def logout_view(request):
    if request.method == 'POST':
        logout(request)
    return redirect('register')


def home(request):
    story = Story.objects.all()
    movies = Movies.objects.all()

    # Admin paneldan qo'shilgan mashhur mahsulotlar
    products = Product.objects.filter(mashhur=True)

    main_banner = None

    return render(request, 'home.html', {
        'story': story,
        'main_banner': main_banner,
        'movies': movies,
        'products': products
    })


def splash(request):
    return render(request, 'splash.html')


def navigation(request):
    story = Story.objects.all()

    return render(request, 'navigation.html', {
        'story': story,
        'categories': Categoriya.objects.all(),
        'genres': Janri.objects.all(),
        'years': Yili.objects.all(),
        'countries': Mamlakat.objects.all(),
    })


def detail_view(request, id):
    movies = get_object_or_404(Movies, id=id)

    return render(request, 'detail_view.html', {
        'movies': movies
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)

    return render(request, 'product_detail.html', {
        'product': product
    })


from django.shortcuts import render

def yangiliklar(request):
    return render(request, 'frontend/yangiliklar.html')


def yangiliklar_detail(request, id):
    news = {
        1: {
            'title': "Narniya: sehrgarning jiyani filmining yangi tizeri chiqdi",
            'image': 'https://kinochi.net/uploads/450x450/c6ab5765e23fbe7700affd622013eb5e.jpg',
            'text': "Greta Gervig rejissyorligidagi yangi Narniya filmi 2027-yilda kinoteatrlarda namoyish etiladi.",
            'body': "Mashhur Narniya olamiga asoslangan yangi film tomoshabinlar orasida katta qiziqish uyg'otmoqda. Filmning yangi tizeri muxlislarga taqdim etildi.",
        },
        2: {
            'title': "Qirg'izistonda zombi-apokalipsis haqida yangi horror film suratga olindi",
            'image': 'https://kinochi.net/uploads/450x450/9f957e4b60f98aec34b9fca5779d554f.jpg',
            'text': "Qirg'iziston kinosi yangi zombi-apokalipsis mavzusidagi suratga olish ishlari bilan o'zgalardan ajralib turadi.",
            'body': "Yangi horror filmda xalqaro va mahalliy aktyorlar ishtirok etadi. Tizer va premyera sanasi muxlislar kutayotgan ma'lumotlardan biridir.",
        },
        3: {
            'title': "Betmenning afsonaviy mototsikli $1,2 million dollarga sotuvga qo'yildi!",
            'image': 'https://kinochi.net/uploads/450x450/5fb3e88ff3f6b4f5ecfe48d6b11a0b14.jpg',
            'text': "Afsonaviy superqahramon filmlaridan olingan original mototsikl auktsionda rekord narxga taklif qilindi.",
            'body': "Mototsikl kino kolleksiyalari orasida katta qiziqish uyg'otmoqda. Xususiy sotuvchi mashina tarixini va uning kino yulduzi sifatidagi o'rnini ta'kidladi.",
        },
        4: {
            'title': "«Duyuna 3» trilogiyasining eng qisqa filmi bo'ladi",
            'image': 'https://kinochi.net/uploads/450x450/df052703b0771daafe984e1f467c75a2.jpg',
            'text': "Yangi Duyuna filmi trilogiyaning eng qisqa davomiyligi bilan kinoteatrlarga chiqishi kutilmoqda.",
            'body': "Filmning prodyuserlari hikoyani tezkor, ammo chuqurroq qayta hikoyalashga e'tibor qaratyapti. Rasmiy treyler yaqinlashib kelayotgan ochilishdan oldin taqdim etiladi.",
        },
    }

    if id not in news:
        raise Http404("Kino yangiligini topib bo'lmadi")

    return render(request, 'frontend/yangiliklar.html', {'news': news[id], 'news_id': id})


from django.shortcuts import render

def lamine(request):
    return render(request, 'lamine.html')