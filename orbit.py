import math
import matplotlib.pyplot as plt
# Sun position
sun_x = 0
sun_y = 0
# Planet starting position
x = 150
y = 0
# Planet velocity
vx = 0
vy = 3
# Gravity strength
G = 0.1
# Lists to store the path
x_points = []
y_points = []
for step in range(1000):
    # Distance from sun
    dx = sun_x - x
    dy = sun_y - y
    distance = math.sqrt(dx*dx + dy*dy)
    # Gravity force
    force = G / (distance * distance)
    # Direction of gravity
    fx = force * dx
    fy = force * dy
    # Change velocity
    vx = vx + fx
    vy = vy + fy
    # Move planet
    x = x + vx
    y = y + vy
    # Save position
    x_points.append(x)
    y_points.append(y)
# Draw orbit
plt.plot(x_points, y_points)
plt.scatter(0, 0)  # Sun
plt.title("Planet Orbit Simulator")
plt.xlabel("X")
plt.ylabel("Y")
plt.show()