from django.db import models


class Genre(models.Model):
    name = models.CharField(max_length=25)
    description = models.TextField()

    class Meta:
        ordering = ['name']
        verbose_name = 'Жанр'
        verbose_name_plural = 'Жанры'
        db_table = 'db_genre'

    def __str__(self):
        return self.name


class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()

    class Meta:
        ordering = ['name']
        verbose_name = 'Автор'
        verbose_name_plural = 'Авторы'
        db_table = 'db_author'

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=200)
    genre = models.ManyToManyField(Genre, related_name='books')
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    published_date = models.DateField()
    description = models.TextField()

    class Meta:
        ordering = ['author', 'title']
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
        db_table = 'db_book'

    def __str__(self):
        return self.title

