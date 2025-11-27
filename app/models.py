from dataclasses import dataclass

@dataclass
class Product:
    title: str
    price: str
    platform: str
    link: str
    image_url: str