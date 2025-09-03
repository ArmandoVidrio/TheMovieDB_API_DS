from typing import List

class Movie:
    def __init__(self, adult: bool, backdropPath: str, genreIds: List[int],
                 id: int, originalLanguage: str, originalTitle: str,
                 overview: str, popularity: float, posterPath: str,
                 releaseDate: str, title: str, video: bool,
                 voteAverage: float, voteCount: int):
        self.adult = adult
        self.backdropPath = backdropPath
        self.genreIds = genreIds
        self.id = id
        self.originalLanguage = originalLanguage
        self.originalTitle = originalTitle
        self.overview = overview
        self.popularity = popularity
        self.posterPath = posterPath
        self.releaseDate = releaseDate
        self.title = title
        self.video = video
        self.voteAverage = voteAverage
        self.voteCount = voteCount

    def toList(movies: List["Movie"]):
        return [{
                "adult": m.adult,
                "backdropPath": m.backdropPath,
                "genreIds": m.genreIds,
                "id": m.id,
                "originalLanguage": m.originalLanguage,
                "originalTitle": m.originalTitle,
                "overview": m.overview,
                "popularity": m.popularity,
                "posterPath": m.posterPath,
                "releaseDate": m.releaseDate,
                "title": m.title,
                "video": m.video,
                "voteAverage": m.voteAverage,
                "voteCount": m.voteCount
        } for m in movies]
