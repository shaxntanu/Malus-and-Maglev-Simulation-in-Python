import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from matplotlib.patches import Rectangle


def malus(theta):
    return np.cos(theta)**2


theta_vals = np.linspace(0, np.pi, 400)
intensity_vals = malus(theta_vals)
fig = plt.figure(figsize=(10,6))
ax_graph = plt.axes([0.1,0.35,0.8,0.6])
ax_slider = plt.axes([0.2,0.15,0.6,0.05])

line, = ax_graph.plot(theta_vals*180/np.pi,
                      intensity_vals,
                      linewidth=3)

point, = ax_graph.plot([0],[1],'ro',markersize=10)

ax_graph.set_title("Malus Law Simulation")
ax_graph.set_xlabel("Angle (degrees)")
ax_graph.set_ylabel("Normalized Intensity")
ax_graph.set_ylim(0,1.1)
ax_graph.grid()

angle_slider = Slider(
    ax_slider,
    "Analyzer Angle (°)",
    0,
    180,
    valinit=0
)

ax_pol = plt.axes([0.35,0.02,0.3,0.1])
ax_pol.set_xlim(-1,1)
ax_pol.set_ylim(-1,1)
ax_pol.axis("off")

fixed = Rectangle((-0.8,-0.05),1.6,0.1,angle=0,color='blue')
ax_pol.add_patch(fixed)

analyzer = Rectangle((-0.8,-0.05),1.6,0.1,color='red')
ax_pol.add_patch(analyzer)

light = Rectangle((-0.2,-0.6),0.4,0.3,color=(1,1,1))
ax_pol.add_patch(light)

def update(val):

    angle_deg = angle_slider.val
    angle_rad = np.deg2rad(angle_deg)

    intensity = malus(angle_rad)

    point.set_data([angle_deg],[intensity])

    
    analyzer.angle = angle_deg

    
    light.set_color((intensity,intensity,intensity))

    fig.canvas.draw_idle()

angle_slider.on_changed(update)

plt.show()