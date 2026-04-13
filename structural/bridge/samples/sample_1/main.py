from abc import ABC, abstractmethod
from dataclasses import dataclass

# region implementor interface


class StreamingQuality(ABC):
    @abstractmethod
    def get_bitrate(self) -> int:
        pass

    @abstractmethod
    def get_resolution(self) -> str:
        pass

    @abstractmethod
    def get_quality_name(self) -> str:
        pass

    @abstractmethod
    def can_stream(self, network_speed: int) -> bool:
        pass


# endregion

# region concrete implementors

class LowQuality(StreamingQuality):
    def get_bitrate(self) -> int:
        return 500

    def get_resolution(self) -> str:
        return '480p'

    def get_quality_name(self) -> str:
        return 'Low Quality'

    def can_stream(self, network_speed: int) -> bool:
        return network_speed >= 1000


class MediumQuality(StreamingQuality):
    def get_bitrate(self) -> int:
        return 1500

    def get_resolution(self) -> str:
        return '720p'

    def get_quality_name(self) -> str:
        return 'Medium Quality'

    def can_stream(self, network_speed: int) -> bool:
        return network_speed >= 3000


class HighQuality(StreamingQuality):
    def get_bitrate(self) -> int:
        return 5000

    def get_resolution(self) -> str:
        return '1080p'

    def get_quality_name(self) -> str:
        return 'High Quality'

    def can_stream(self, network_speed: int) -> bool:
        return network_speed >= 6000


class UltraHDQuality(StreamingQuality):
    def get_bitrate(self) -> int:
        return 1500

    def get_resolution(self) -> str:
        return '4K'

    def get_quality_name(self) -> str:
        return 'Ultra HD Quality (4K)'

    def can_stream(self, network_speed: int) -> bool:
        return network_speed >= 25000


# endregion

# region abstraction

class MediaContent(ABC):
    def __init__(self, quality: StreamingQuality):
        self.quality = quality
        self.is_playing = False

    @abstractmethod
    def play(self, network_speed: int) -> bool:
        pass

    @abstractmethod
    def stop(self) -> None:
        pass

    @abstractmethod
    def get_info(self) -> str:
        pass

    def set_quality(self, quality: StreamingQuality):
        self.quality = quality
        print(f'Quality changed to : {quality.get_quality_name()}')


# endregion

# region refined abstraction

@dataclass
class Movie:
    title: str
    duration: int
    genre: str
    year: int


class MovieContent(MediaContent):
    def __init__(self, quality: StreamingQuality, movie: Movie):
        super().__init__(quality)
        self.movie = movie
        self.current_position = 0

    def play(self, network_speed: int) -> bool:
        if not self.quality.can_stream(network_speed):
            print(
                f'Cannot stream {self.movie.title} at '
                f'{self.quality.get_quality_name()}'
            )
            print(
                f'Network speed: {network_speed} kbps, '
                f'required >= {self.quality.get_bitrate()} kbps'
            )
            return False

        self.is_playing = True
        print(f'Playing {self.movie.title}')
        print(f'    Quality: {self.quality.get_quality_name()}')
        print(f'    Resolution: {self.quality.get_resolution()}')
        print(f'    Bitrate: {self.quality.get_bitrate()}')
        return True

    def stop(self) -> None:
        self.is_playing = False
        print(f'    Stopped {self.movie.title}')

    def get_info(self) -> str:
        return (
            f'Movie: {self.movie.title} ({self.movie.year}), '
            f'{self.movie.duration}min, '
            f'{self.movie.genre}'
        )


# endregion

# region client

if __name__ == '__main__':
    low_quality = LowQuality()
    medium_quality = MediumQuality()
    high_quality = HighQuality()
    ultra_hd_quality = UltraHDQuality()

    movie = Movie(title='Movie 1', duration=125, genre='drama', year=2000)

    movie_content = MovieContent(quality=high_quality, movie=movie)

    movie_content.play(3000)

# endregion
