"""Cube plotter. Takes a list of numbers and plots their cubic values on the chart
Author: Dmitrii Dolgov
May 3rd 2026
    """
import matplotlib.pyplot as plt

values=[1,2,3,4,5]
cubes=[1,8,27,64,125]

#plotting first 5 cubes and saving the picture
plt.plot(values, cubes)
plt.title("First 5 Cubes")
plt.xlabel("Values")
plt.ylabel("Cubes")
plt.savefig("cubes_5.png")

#plotting first 5000 cubes and saving the picture
values=[i for i in range(1,5001)]
cubes = [i**3 for i in values]
plt.plot(values, cubes)
plt.title("First 5000 Cubes")
plt.xlabel("Values")
plt.ylabel("Cubes")
plt.savefig("cubes_5000.png")


