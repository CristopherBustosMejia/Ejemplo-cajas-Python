from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import matplotlib.pyplot as plt
import random


class Visualizer:

    def __init__(self, pallet):
        self.pallet = pallet

    def _draw_box(self, ax, placement):

        x = placement.x
        y = placement.y
        z = placement.z

        w = placement.box.width
        d = placement.box.depth
        h = placement.box.height

        vertices = [

            [x,     y,     z],
            [x+w,   y,     z],
            [x+w,   y+d,   z],
            [x,     y+d,   z],

            [x,     y,     z+h],
            [x+w,   y,     z+h],
            [x+w,   y+d,   z+h],
            [x,     y+d,   z+h],
        ]

        faces = [

            [vertices[0], vertices[1], vertices[2], vertices[3]],
            [vertices[4], vertices[5], vertices[6], vertices[7]],
            [vertices[0], vertices[1], vertices[5], vertices[4]],
            [vertices[2], vertices[3], vertices[7], vertices[6]],
            [vertices[1], vertices[2], vertices[6], vertices[5]],
            [vertices[4], vertices[7], vertices[3], vertices[0]],
        ]

        color = (
            random.random(),
            random.random(),
            random.random(),
            0.7
        )

        poly = Poly3DCollection(
            faces,
            facecolors=color,
            edgecolors="black",
            linewidths=1
        )

        ax.add_collection3d(poly)

        ax.text(
            x + w/2,
            y + d/2,
            z + h/2,
            placement.box.id,
            color="black",
            ha="center"
        )

    def show(self):

        fig = plt.figure(figsize=(10,8))
        ax = fig.add_subplot(111, projection="3d")

        ax.set_xlim(0, self.pallet.width)
        ax.set_ylim(0, self.pallet.depth)
        ax.set_zlim(0, self.pallet.height)

        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.set_zlabel("Z")

        for placement in self.pallet.boxes:
            self._draw_box(ax, placement)

        plt.tight_layout()
        plt.show()