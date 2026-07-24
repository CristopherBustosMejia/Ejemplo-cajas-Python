from dataclasses import dataclass

@dataclass
class Box:
        id: str
        width: float
        depth: float
        height: float

        @property
        def volume(self):
                return self.width * self.depth * self.height