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

    def __str__(self):
        return (
        f"Title: {self.title}\n"
        f"Release Date: {self.releaseDate}\n"
        f"ID: {self.id}\n"
        f"Original Language: {self.originalLanguage}\n"
        f"Original Title: {self.originalTitle}\n"
        f"Adult: {self.adult}\n"
        f"Backdrop Path: {self.backdropPath}\n"
        f"Poster Path: {self.posterPath}\n"
        f"Popularity: {self.popularity}\n"
        f"Vote Average: {self.voteAverage}\n"
        f"Vote Count: {self.voteCount}\n"
        f"Video: {self.video}\n"
        f"Genre IDs: {self.genreIds}\n"
        f"Overview: {self.overview}\n"
    )