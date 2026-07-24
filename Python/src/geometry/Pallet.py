from .Collision import collides, inside_pallet

class Pallet:

    def __init__(self, width, depth, height):
        self.width = width
        self.depth = depth
        self.height = height
        self.boxes = []

    def add(self, placement):
        self.boxes.append(placement)

    def try_add(self, placement):
        if not inside_pallet(self, placement):
            return False
        for current in self.boxes:
            if collides(current, placement):
                return False

        self.boxes.append(placement)
        return True