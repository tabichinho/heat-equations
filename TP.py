"""
Created on Thu Feb 15 12:27:05 2024
Nom :   TABICH                   Prénom :      Ilhan               Classe : 
@author: ipsa
"""
import numpy as np 
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.animation import FuncAnimation

print("2D heat equation solver,finite difference method")

plate_length = 50
max_iter_time = 100   # 100
alpha = 1     
delta_x = 1   
delta_t = (delta_x ** 2)/(4 * alpha)

gamma = (alpha * delta_t) / (delta_x ** 2)
print("delta_t=",delta_t,"delta_x=",delta_x,"gamma=",gamma," conditions de stabilité delta_t <= 1/gamma ?")

# Initialize solution: the grid of T(k, i, j)
T = np.empty((max_iter_time, plate_length, plate_length))

# Initial condition everywhere inside the grid
T_initial = 800
T_border = 50
#T_top = 800  # 500 °C    #   500  #  500  #   800  #   100 # 20
#T_left = 800    # 20  °C    #   20  #  500  #   250  #  200 # 250
#T_bottom = 500  # 20   °C   #   500 #  500  #   40  #  500   # 40
#T_right = 100   # 20  °C    #   20   # 20    #   800 #   200  # 600

T.fill(T_initial)

center_x, center_y = plate_length // 2, plate_length //2
radius = plate_length // 2

for i in range(plate_length):
    for j in range(plate_length):
        dist = np.sqrt((i - center_x)**2 + (j - center_y)**2)
        if dist <= radius:
            T[:,i,j] = T_initial
        else:
            T[:,i,j] = T_border

# Set the boundary conditions
#T[:, (plate_length-1):, :] = T_top
#T[:, :, :1] = T_left
#T[:, :1, 1:] = T_bottom
#T[:, :, (plate_length-1):] = T_right


def calculate(T):
    for k in range(0, max_iter_time-1, 1):
        for i in range(1, plate_length-1, delta_x):
            for j in range(1, plate_length-1, delta_x):
                T[k + 1, i, j] = gamma * (T[k][i+1][j] + T[k][i-1][j] + T[k][i][j+1] + T[k][i][j-1] - 4*T[k][i][j]) + T[k][i][j]
    return T

T = calculate(T)

def plotheatmap(T_k, k):
    # Clear the current plot figure
    plt.clf()
    plt.title(f"Température à t = {k*delta_t:.3f} secondes")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.pcolormesh(T_k, cmap=plt.cm.jet, vmin=0, vmax=800)
    plt.colorbar(label="Température (K)")
    return plt
    
def animate(k):
    plotheatmap(T[k], k)

anim = animation.FuncAnimation(plt.figure(), animate, interval=100, frames=max_iter_time, repeat=False)
#anim.save("fdm_2d_heat_equation_solution.gif")


def display_at_time(time):
    k = int(time / delta_t)
    if k >= max_iter_time:
        print(f"Le temps spécifié ({time}s) dépasse le temps maximum simulé({max_iter_time * delta_t}s).")
    else:
        plotheatmap(T[k], k)
        plt.show()
        
user_time = float(input("Entrez le temps (en secondes) pour afficher la carte de température: "))
display_at_time(user_time)

#print("Done!")
#print("**********************************************************************")
#print("2D heat equation solver,finite difference method")
#print("**********************************************************************")
#print('T initial =', T_initial,'°C')
#print("**********************************************************************")
#print('T_top=', T_top,'°C,','T_left=',T_left,'°C,','T_bottom=',T_bottom ,'°C,','T_right =',T_right,'°C,')
#print("**********************************************************************")
#print("delta_t=",delta_t,"delta_x=",delta_x,"gamma=",gamma,)
