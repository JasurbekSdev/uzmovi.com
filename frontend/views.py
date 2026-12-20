from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from django.utils.http import url_has_allowed_host_and_scheme
from django.http import Http404
from types import SimpleNamespace
from .models import Story, Movies, Product, Categoriya, Janri, Yili, Mamlakat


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
                                			if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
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
    	return render(request, 'home.html', {'story': Story.objects.all(), 'main_banner': None, 'movies': Movies.objects.all(), 'products': Product.objects.filter(mashhur=True)})


def splash(request):
    	return render(request, 'splash.html')


def navigation(request):
    	return render(request, 'navigation.html', {'story': Story.objects.all(), 'categories': Categoriya.objects.all(), 'genres': Janri.objects.all(), 'years': Yili.objects.all(), 'countries': Mamlakat.objects.all()})


def detail_view(request, id):
    	movies = Movies.objects.filter(id=id).first()
	if movies is None:
        		fallback = {
                    			2: ('GOAT: Katta orzular sari', 'https://images.uzmovi.net/2026-07-01/2d3862e183566dfe256c38322fc7fd08.jpg'),
                    			3: ("O'yinchoqlar tarixi 5", 'https://images.uzmovi.net/2026-06-23/072dfda858a55db4b9712e65d1e55c18.jpg'),
                    			4: ('Minionlar va maxluqlar', 'https://images.uzmovi.net/2026-08-17/262cf81b783e19d2d672b0fc576ff926.jpg'),
                    			5: ('Uzuklar hukmdori: Qudrat uzuklari', 'https://images.uzmovi.net/2026-11-14/81e1d040c8d75565cae998740e3c7d05.png'),
                    			6: ('5-14 kun', 'https://images.uzmovi.net/2026-11-16/d30cba89680667dd1962aeedf84eef33.png'),
                    			7: ('Hovli', 'https://images.uzmovi.net/2026-09-09/0c04f058ac09478714b81529e3340d51.jpg'),
                    			8: ("Oltin qo'llar", 'https://images.uzmovi.net/ii/1638786666/870d764e/36979469.jpg'),
                }
        		if id not in fallback:
                    			raise Http404('Kino topilmadi')
                    		title, image = fallback[id]
		movies = SimpleNamespace(kino_nomi=title, kino_rasmi=SimpleNamespace(name=image, url=image), kino_haqida_qisqacha='Premyera kontenti.', tili="O'zbek tilida", davomiyligi='-', yosh_chegarasi='-', janri='Multfilm', yil='2026', mamlakat='AQSh', qisqa_videolar=SimpleNamespace(all=lambda: []))
	return render(request, 'detail_view.html', {'movies': movies})


def product_detail(request, pk):
    	product = get_object_or_404(Product, pk=pk)
	return render(request, 'product_detail.html', {'product': product})


def yangiliklar(request):
    	return render(request, 'frontend/yangiliklar.html')


def yangiliklar_detail(request, id):
    	news = {
            		1: {'title': 'Narniya: sehrgarning jiyani filmining yangi tizeri chiqdi', 'image': 'https://kinochi.net/uploads/450x450/c6ab5765e23fbe7700affd622013eb5e.jpg'},
            		2: {'title': "Qirg'izistonda zombi-apokalipsis haqida yangi horror film suratga olindi", 'image': 'https://kinochi.net/uploads/450x450/9f957e4b60f98aec34b9fca5779d554f.jpg'},
            		3: {'title': "Betmenning afsonaviy mototsikli $1,2 million dollarga sotuvga qo'yildi!", 'image': 'https://kinochi.net/uploads/450x450/5fb3e88ff3f6b4f5ecfe48d6b11a0b14.jpg'},
            		4: {'title': '«Duyuna 3» trilogiyasining eng qisqa filmi bo\'ladi', 'image': 'https://kinochi.net/uploads/450x450/df052703b0771daafe984e1f467c75a2.jpg'},
        }
    	if id not in news:
            		raise Http404('Kino yangiligini topib bo\'lmadi')
            	return render(request, 'frontend/yangiliklar.html', {'news': news[id], 'news_id': id})


def lamine(request):
    	return render(request, 'lamine.html')
