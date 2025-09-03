from typing import List
from MovieSearchService import MovieSearchService
from Movie import Movie

class MovieController:
    def __init__(self, service):
        self._service = service

    def get_movies_by_title(self, title: str) -> List[Movie]:
        return self._service.SearchMoviesByTitle(title)


if __name__ == "__main__":
    service = MovieSearchService()
    controller = MovieController(service)

    movies = controller.GetMovieByTitle("Terminator")
    print(Movie.toList(movies))
    