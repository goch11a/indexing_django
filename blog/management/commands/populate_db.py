from django.core.management.base import BaseCommand
from blog.models import Post, Categori, Comment
from django.contrib.auth.models import User
from faker import Faker
import random



class Command(BaseCommand):
    help = 'Describe what your custom command does here'


    def  handle(self, *args, **options):
        fake = Faker()
        for _ in range(10):
            User.objects.create_user(username=fake.user_name(), email=fake.email(), password='password')

        users = User.objects.all()

        categories = []

        for _ in range(5):
            categori, _ = Categori.objects.get_or_create(name=fake.word())    
            categories.append(categori)


        for _ in range(50):
            post = Post.objects.create(
                title = fake.sentence(),
                content = ' '.join(fake.paragraph(nb_sentences=3)),
                author = random.choice(users)
            )
            post.category.set(random.sample(categories, random.randint(1, len(categories))))

        posts = Post.objects.all()

        for _ in range(200):
            Comment.objects.create(
                content = fake.paragraph(nb_sentences=random.randint(1, 5)),
                post = random.choice(posts),
                author = random.choice(users)

            )
        
        self.stdout.write(self.style.SUCCESS('Describe what your custom command does here!'))