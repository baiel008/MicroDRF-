from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from micro_app.models import *
from faker import Faker
import random
from django.contrib.auth.hashers import make_password


class Command(BaseCommand):
    help = 'Заполняет базу данных тестовыми данными'

    def handle(self, *args, **kwargs):
        fake = Faker(['ru_RU'])

        self.stdout.write('Начинаю заполнение данных...')

        # 1. Создаем пользователей
        self.stdout.write('Создаю пользователей...')
        users = []
        for i in range(20):
            user = UserProfile.objects.create(
                username=fake.user_name() + str(i),
                email=fake.email(),
                password=make_password('password123'),
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                age=random.randint(18, 60),
                bio=fake.text(max_nb_chars=200),
                is_official=random.choice([True, False]),
                close_account=False
            )
            users.append(user)
        self.stdout.write(self.style.SUCCESS(f'Создано {len(users)} пользователей'))

        # 2. Создаем подписки
        self.stdout.write('Создаю подписки...')
        following_count = 0
        for user in users:
            # Каждый пользователь подписывается на 3-7 случайных пользователей
            followers_to_create = random.sample([u for u in users if u != user], random.randint(3, 7))
            for follow_user in followers_to_create:
                try:
                    Following.objects.create(
                        follower=user,
                        following=follow_user
                    )
                    following_count += 1
                except:
                    pass
        self.stdout.write(self.style.SUCCESS(f'Создано {following_count} подписок'))

        # 3. Создаем хэштеги
        self.stdout.write('Создаю хэштеги...')
        hashtags = []
        hashtag_names = ['python', 'django', 'coding', 'travel', 'food', 'fitness',
                         'photography', 'nature', 'art', 'music', 'tech', 'fashion',
                         'lifestyle', 'design', 'business', 'motivation']
        for name in hashtag_names:
            hashtag = HashTag.objects.create(hashtag_name=name)
            hashtags.append(hashtag)
        self.stdout.write(self.style.SUCCESS(f'Создано {len(hashtags)} хэштегов'))

        # 4. Создаем посты
        self.stdout.write('Создаю посты...')
        posts = []
        for user in users:
            # Каждый пользователь создает 2-5 постов
            for _ in range(random.randint(2, 5)):
                post = Post.objects.create(
                    author=user,
                    description=fake.text(max_nb_chars=300)
                )
                # Добавляем случайные хэштеги
                post.hashtag.set(random.sample(hashtags, random.randint(1, 4)))
                # Отмечаем случайных пользователей
                post.people.set(random.sample(users, random.randint(0, 3)))
                posts.append(post)
        self.stdout.write(self.style.SUCCESS(f'Создано {len(posts)} постов'))

        # 5. Создаем контент постов
        self.stdout.write('Создаю контент постов...')
        content_count = 0
        for post in posts:
            # Каждый пост имеет 1-3 файла контента
            for _ in range(random.randint(1, 3)):
                PostContent.objects.create(
                    post=post,
                    content=ContentFile(b'fake content', name=f'content_{random.randint(1, 1000)}.jpg')
                )
                content_count += 1
        self.stdout.write(self.style.SUCCESS(f'Создано {content_count} файлов контента'))

        # 6. Создаем лайки на посты
        self.stdout.write('Создаю лайки на посты...')
        like_count = 0
        for post in posts:
            # Каждый пост лайкают 5-15 случайных пользователей
            likers = random.sample(users, random.randint(5, min(15, len(users))))
            for liker in likers:
                try:
                    PostLike.objects.create(
                        user=liker,
                        post=post,
                        like=True
                    )
                    like_count += 1
                except:
                    pass
        self.stdout.write(self.style.SUCCESS(f'Создано {like_count} лайков'))

        # 7. Создаем комментарии
        self.stdout.write('Создаю комментарии...')
        reviews = []
        for post in posts:
            # Каждый пост имеет 2-8 комментариев
            for _ in range(random.randint(2, 8)):
                review = Review.objects.create(
                    user=random.choice(users),
                    post=post,
                    comment=fake.text(max_nb_chars=150),
                    parent=None
                )
                reviews.append(review)

        # Создаем ответы на комментарии
        for _ in range(len(reviews) // 3):
            parent_review = random.choice(reviews)
            Review.objects.create(
                user=random.choice(users),
                post=parent_review.post,
                comment=fake.text(max_nb_chars=100),
                parent=parent_review
            )
        self.stdout.write(self.style.SUCCESS(f'Создано {Review.objects.count()} комментариев'))

        # 8. Создаем лайки на комментарии
        self.stdout.write('Создаю лайки на комментарии...')
        review_like_count = 0
        for review in reviews:
            # Каждый комментарий лайкают 1-5 случайных пользователей
            likers = random.sample(users, random.randint(1, min(5, len(users))))
            for liker in likers:
                try:
                    ReviewLike.objects.create(
                        user=liker,
                        review=review,
                        like=True
                    )
                    review_like_count += 1
                except:
                    pass
        self.stdout.write(self.style.SUCCESS(f'Создано {review_like_count} лайков на комментарии'))

        # 9. Создаем Stories
        self.stdout.write('Создаю Stories...')
        stories = []
        for user in random.sample(users, 10):  # 10 пользователей создают stories
            for _ in range(random.randint(1, 3)):
                story = Stories.objects.create(
                    user=user,
                    content=ContentFile(b'fake story', name=f'story_{random.randint(1, 1000)}.mp4'),
                    is_active=random.choice([True, False])
                )
                stories.append(story)
        self.stdout.write(self.style.SUCCESS(f'Создано {len(stories)} stories'))

        # 10. Создаем Nots для некоторых пользователей
        self.stdout.write('Создаю Nots...')
        nots_count = 0
        for user in random.sample(users, 5):  # 5 пользователей создают nots
            Nots.objects.create(
                user=user,
                description=fake.text(max_nb_chars=100)
            )
            nots_count += 1
        self.stdout.write(self.style.SUCCESS(f'Создано {nots_count} nots'))

        # 11. Создаем архивы
        self.stdout.write('Создаю архивы...')
        archive_count = 0
        for user in random.sample(users, 5):  # 5 пользователей создают архивы
            archive = Archive.objects.create(user=user)
            # Добавляем в архив несколько stories
            user_stories = Stories.objects.filter(user=user)
            for story in user_stories[:2]:
                ArchiveItems.objects.create(
                    archive=archive,
                    stories=story
                )
            archive_count += 1
        self.stdout.write(self.style.SUCCESS(f'Создано {archive_count} архивов'))

        self.stdout.write(self.style.SUCCESS('✅ Все данные успешно созданы!'))
        self.stdout.write(self.style.SUCCESS(f'''
        Статистика:
        - Пользователи: {UserProfile.objects.count()}
        - Подписки: {Following.objects.count()}
        - Хэштеги: {HashTag.objects.count()}
        - Посты: {Post.objects.count()}
        - Контент постов: {PostContent.objects.count()}
        - Лайки на посты: {PostLike.objects.count()}
        - Комментарии: {Review.objects.count()}
        - Лайки на комментарии: {ReviewLike.objects.count()}
        - Stories: {Stories.objects.count()}
        - Nots: {Nots.objects.count()}
        - Архивы: {Archive.objects.count()}
        '''))