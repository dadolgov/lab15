"""Cube plotter. Takes a list of numbers and plots their cubic values on the chart
Author: Dmitrii Dolgov
May 3rd 2026
    """
import matplotlib.pyplot as plt

values=[i for i in range(1,6)]
print(values)
cubes=[i**3 for i in values]
print(cubes)
