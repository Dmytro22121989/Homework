class Movie:
    def __init__(self, title, director, year_of_release):
        self.title = title
        self.director = director
        self.year_of_release = year_of_release

    def information(self):
        return f'"{self.title}" ({self.year_of_release}), reżyseria: {self.director}'

if __name__ == "__main__":
    movie_1 = Movie("Incepcja", "Christopher Nolan", 2010)
    movie_2 = Movie("Pulp Fiction", "Quentin Tarantino", 1994)

    print(movie_1.information())
    print(movie_2.information()) 