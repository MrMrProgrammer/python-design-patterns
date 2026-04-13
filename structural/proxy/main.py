from abc import ABC, abstractmethod
from typing import Optional

# region subject interface


class Image(ABC):
    @abstractmethod
    def display(self):
        raise NotImplementedError


# endregion

# region real subject


class RealImage(Image):
    def __init__(self, filename: str):
        self.filename = filename
        self.load_image()

    def display(self):
        print(f'displaying image with filename: {self.filename}')

    def load_image(self):
        print(f'loading image with filename: {self.filename}')


# endregion

# region proxy

class ProxyImage(Image):
    def __init__(self, filename: str):
        self.filename = filename
        self.real_image: Optional[RealImage] = None

    def display(self):
        if self.real_image is None:
            self.real_image = RealImage(self.filename)

        self.real_image.display()


# endregion

# region client

if __name__ == "__main__":
    img = ProxyImage("test.jpg")
    if input("would you like to see the real image? ") == "y":
        img.display()

# endregion
