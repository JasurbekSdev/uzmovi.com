from django.db import models

class Story(models.Model):
    img = models.ImageField(upload_to="story")
    story_nom = models.CharField(max_length=100)

    def __str__(self):
        return self.story_nom   

class Categoriya(models.Model):
    kino_categoriyasi = models.CharField(max_length=100)
    def __str__(self):
        return self.kino_categoriyasi

class Janri(models.Model):
    janri = models.CharField(max_length=100)


    def __str__(self):
        return self.janri

class Yili(models.Model):
    yil = models.CharField(max_length=100)


    def __str__(self):
        return self.yil

class Mamlakat(models.Model):
    mamlakat = models.CharField(max_length=100)

    def __str__(self):
        return self.mamlakat


class Movies(models.Model):
    kino_rasmi = models.ImageField(upload_to="kino")
    kino_nomi = models.CharField(max_length=100)
    kino_haqida_qisqacha = models.TextField()
    tili = models.CharField(max_length=100, blank=True)
    davomiyligi = models.CharField(max_length=100, blank=True)
    yosh_chegarasi = models.CharField(max_length=20, blank=True)
    janri = models.ForeignKey(Janri, on_delete=models.CASCADE)
    yil = models.ForeignKey(Yili, on_delete=models.CASCADE)
    mamlakat = models.ForeignKey(Mamlakat, on_delete=models.CASCADE)
    kino_categoriyasi = models.ForeignKey(Categoriya, on_delete=models.CASCADE)

    def __str__(self):
        return self.kino_nomi


class MovieVideo(models.Model):
    movie = models.ForeignKey(Movies, on_delete=models.CASCADE, related_name="qisqa_videolar")
    nomi = models.CharField(max_length=150, blank=True)
    video = models.FileField(upload_to="kino/qisqa-videolar")

    def __str__(self):
        return self.nomi or f"{self.movie.kino_nomi} - qisqa video"



from django.db import models


class Product(models.Model):
    nomi = models.CharField(max_length=200)
    rasmi = models.ImageField(upload_to="products/")

    narxi = models.IntegerField()
    eski_narxi = models.IntegerField(blank=True, null=True)

    original = models.BooleanField(default=False)

    chegirma = models.CharField(max_length=100, blank=True)

    reyting = models.FloatField(default=4.9)
    sharhlar = models.IntegerField(default=0)

    mashhur = models.BooleanField(default=True)

    def __str__(self):
        return self.nomi


