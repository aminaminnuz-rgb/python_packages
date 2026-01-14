from packages.rectangle import area as a , peri as p
import packages.circle
from packages.circle import peri 
from packages.T3D.sphere import s_area , Volume
from packages.T3D.cuboid import s_area as s , Volume as v

print("area of rectangle=" , a(10,5))
print("Perimeter of reactangle=",p(10,5))

print("Area of Circle",packages.circle.area(5))
print("Perimeter of Circle",peri(7))

print("Surface Area of sphere =",s_area(7))
print("Volume  of sphere =",Volume(7))

print("Surfar Area =",s(2,3,4))
print("Volume of cuboid=",v(1,2,3))




