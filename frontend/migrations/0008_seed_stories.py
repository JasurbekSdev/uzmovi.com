import shutil
from pathlib import Path

from django.conf import settings
from django.db import migrations

SEED_DIR = Path(__file__).resolve().parent.parent / 'seed_media' / 'story'

STORIES = [
    ('premyera-yirtqich-yuragi.jpg', "Yirtqich yuragi"),
    ('mentalist-ruxshunos.jpg', "Ruxshunos"),
    ('odisseya-2026.jpg', "Odisseya"),
    ('qudrat-uzuklari.jpg', "Qudrat uzuklari"),
    ('turk-serial-hovli.jpg', "Hovli"),
    ('multfilm-goat.jpg', "GOAT"),
    ('soxta-ayblov.jpg', "Soxta ayblov"),
    ('aka-uka-hind-kino.jpg', "Aka-uka"),
    ('latanlanganlar-oroli.jpg', "La'natlanganlar oroli"),
    ('imperatorning-nikohi.jpg', "Imperator nikohi"),
]


def seed_stories(apps, schema_editor):
    Story = apps.get_model('frontend', 'Story')
    if Story.objects.exists():
        return  # never touch stories added through the admin
    dest = Path(settings.MEDIA_ROOT) / 'story'
    dest.mkdir(parents=True, exist_ok=True)
    for filename, title in STORIES:
        src = SEED_DIR / filename
        if not src.exists():
            continue
        shutil.copyfile(src, dest / filename)
        Story.objects.create(img='story/' + filename, story_nom=title)


class Migration(migrations.Migration):
    dependencies = [('frontend', '0007_movies_davomiyligi_movies_tili_movies_yosh_chegarasi_and_more')]
    operations = [migrations.RunPython(seed_stories, migrations.RunPython.noop)]
