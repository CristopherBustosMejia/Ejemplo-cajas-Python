from geometry.Pallet import Pallet
from geometry.Box import Box
from geometry.Placement import Placement
from geometry.Visualizer import Visualizer

pallet = Pallet(120,100,100)

box1 = Box("A", 40,30,20)
box2 = Box("B", 30,30,40)
box3 = Box("C", 20,20,60)
box4 = Box("D", 40,40,20)

print(pallet.try_add(Placement(box1,0,0,0)))
print(pallet.try_add(Placement(box2,40,0,0)))
print(pallet.try_add(Placement(box3,70,0,0)))
print(pallet.try_add(Placement(box4,0,40,0)))

Visualizer(pallet).show()