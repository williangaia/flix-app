from genres.repository import GenreRepository


class GenreService:
    def __init__(self):
        self.genre_respository = GenreRepository()

    def get_genres(self):
        return self.genre_respository.get_genres()

    def create_genre(self, name):
        genre = dict(
            name=name,
        )
        return self.genre_respository.create_genres(genre)
