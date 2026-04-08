import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from matplotlib.animation import FuncAnimation
g = 9.81

k0 = 20    
m0 = 1.0  
z = 2.0     
v = 0
dt = 0.02
def magnetic_force(z, k):
    return k/(z**2 + 0.1)
fig, ax = plt.subplots(figsize=(6,7))
plt.subplots_adjust(bottom=0.25)

ax.set_xlim(-1,1)
ax.set_ylim(0,5)
ax.set_title("Magnetic Levitation Simulation")
ax.set_ylabel("Height")

magnet = plt.Rectangle((-0.6,0),1.2,0.3,color='black')
ax.add_patch(magnet)

object_plot, = ax.plot([0],[z],'ro',markersize=18)

ax_k = plt.axes([0.2,0.15,0.65,0.03])
ax_m = plt.axes([0.2,0.1,0.65,0.03])

slider_k = Slider(ax_k,"Magnetic Strength",5,60,valinit=k0)
slider_m = Slider(ax_m,"Mass",0.5,5,valinit=m0)

def update(frame):
    global z,v

    k = slider_k.val
    m = slider_m.val

    Fm = magnetic_force(z,k)
    Fg = m*g

    a = (Fm - Fg)/m

    v += a*dt
    z += v*dt

    if z < 0.4:
        z = 0.4
        v = 0

    object_plot.set_data([0],[z])

    return object_plot,

ani = FuncAnimation(fig,update,interval=20)

plt.show()