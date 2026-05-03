"""Cube plotter. Takes a list of numbers and plots their cubic values on the chart
Author: Dmitrii Dolgov
May 3rd 2026
    """
import matplotlib.pyplot as plt

values=[1,2,3,4,5]
cubes=[1,8,27,64,125]

plt.plot(values, cubes)
plt.show()

