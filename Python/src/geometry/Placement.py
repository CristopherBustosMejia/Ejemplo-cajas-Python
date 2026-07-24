from dataclasses import dataclass
from .Box import Box

@dataclass
class Placement:

    box: Box
    x: float
    y: float
    z: float

    @property
    def min_x(self):
        return self.x

    @property
    def max_x(self):
        return self.x + self.box.width

    @property
    def min_y(self):
            return self.x
    
    @property
    def max_y(self):
        return self.y + self.box.depth

    @property
    def min_z(self):
        return self.z

    @property
    def max_z(self):
        return self.z + self.box.height