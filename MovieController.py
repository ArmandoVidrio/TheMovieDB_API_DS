from typing import List
from MovieSearchService import MovieSearchService
from Movie import Movie

class MovieController:
    def __init__(self, service):
        self._service = service

    def get_movies_by_title(self, title: str) -> List[Movie]:
        return self._service.search_movies_by_title(title)


if __name__ == "__main__":
    service = MovieSearchService()
    controller = MovieController(service)

    movies = controller.get_movies_by_title("Terminator")
    for m in movies:
        print(m)