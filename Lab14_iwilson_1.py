'''
Program Name: Cosine Wave Plotter
Author: Isaac Wilson
Program Purpose: Plots useful equations using matplotlib
Date: 8/6/2025
'''

import matplotlib.pyplot as plt
import math

input_values = range(1,100)
cos_values = [math.cos(x) for x in input_values]
plt.style.use('classic')
fig, ax = plt.subplots()

ax.plot(input_values, cos_values, linewidth=3)

#Set char title and label axes.
ax.set_title("Cosine wave", fontsize =20)
ax.set_xlabel("Value", fontsize=12)
ax.set_ylabel("Cosine of Value", fontsize=12)

# Set size of tick labels.

ax.tick_params(labelsize=10)

plt.show()
