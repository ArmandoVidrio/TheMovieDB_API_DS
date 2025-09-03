import requests
from typing import List
from Movie import Movie

class MovieSearchService:
    def __init__(self):
        self._api_key = "eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiI2NGJmZDE5NzEzNTRiYjg2YWI2MTc1MWU1YTdkOTc2MyIsIm5iZiI6MTc1Njg3MTQzMi41ODMwMDAyLCJzdWIiOiI2OGI3YmIwODc2MThiZDM1YzExYmFmMWUiLCJzY29wZXMiOlsiYXBpX3JlYWQiXSwidmVyc2lvbiI6MX0.XbMV4PGH9HN2fwYlTgeewxjIMW6sBABcwwA-dXayA2U"


    def search_movies_by_title(self, title: str) -> List[Movie]:
        headers = headers = {
            "Authorization": f"Bearer {self._api_key}",
            "accept": "application/json"
        }

        url = f"https://api.themoviedb.org/3/search/movie?query={title}&include_adult=false&language=en-US&page=1"
    

        response = requests.get(url, headers=headers)
        data = response.json()

        movies = []
        for result in data.get("results", []):
            movie = Movie(
                adult=result.get("adult", False),
                backdropPath=result.get("backdrop_path"),
                genreIds=result.get("genre_ids", []),
                id=result.get("id"),
                originalLanguage=result.get("original_language"),
                originalTitle=result.get("original_title"),
                overview=result.get("overview"),
                popularity=result.get("popularity"),
                posterPath=result.get("poster_path"),
                releaseDate=result.get("release_date"),
                title=result.get("title"),
                video=result.get("video", False),
                voteAverage=result.get("vote_average"),
                voteCount=result.get("vote_count")
            )
            movies.append(movie)

        return movies
    
