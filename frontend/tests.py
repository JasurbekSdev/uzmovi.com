from django.test import TestCase
from django.contrib.auth.models import User
from .models import Categoriya, Janri, Mamlakat, Yili, Movies


class MovieDetailViewTests(TestCase):
    def test_goat_detail_uses_database_fields(self):
        category = Categoriya.objects.create(kino_categoriyasi='Multfilmlar')
        genre = Janri.objects.create(janri='Multfilm')
        country = Mamlakat.objects.create(mamlakat='AQSH')
        year = Yili.objects.create(yil='2026')
        Movies.objects.create(
            id=2,
            kino_rasmi='kino/goat.jpg',
            kino_nomi='GOAT: Katta orzular sari',
            kino_haqida_qisqacha='Echki orzulari haqida.',
            janri=genre,
            mamlakat=country,
            yil=year,
            kino_categoriyasi=category,
            tili="O'zbek tilida",
            davomiyligi='1 soat 40 daqiqa',
            yosh_chegarasi='6+',
        )

        response = self.client.get('/detail_view/2/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'GOAT: Katta orzular sari')
        self.assertContains(response, "O'zbek tilida")
        self.assertContains(response, '1 soat 40 daqiqa')
        self.assertContains(response, '6+')


class NewsDetailViewTests(TestCase):
    def test_four_hollywood_news_have_separate_ids(self):
        for news_id, expected_title in {
            1: 'Narniya',
            2: "Qirg'izistonda",
            3: 'Betmenning',
            4: 'Duyuna',
        }.items():
            response = self.client.get(f'/yangiliklar/{news_id}/')
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, expected_title)

    def test_unknown_news_id_returns_404(self):
        response = self.client.get('/yangiliklar/999/')
        self.assertEqual(response.status_code, 404)


class RegistrationTests(TestCase):
    def test_registration_accepts_weak_password(self):
        response = self.client.post('/register/', {
            'username': 'weak-password-user',
            'password1': '123',
            'password2': '123',
        })

        self.assertRedirects(response, '/')
        self.assertTrue(User.objects.filter(
            username='weak-password-user'
        ).exists())
