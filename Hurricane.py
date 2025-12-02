from fitting_functions import *
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
data = np.loadtxt("tips.CSV", delimiter=",",dtype=str, skiprows=1)
pressure = data[:, 1].astype(float)#mB
speed = data[:, 2].astype(float)#kt
params_x, _ = curve_fit(linear, pressure, speed)
m,b = params_x
assert mB_toPa(5) == 500
assert rounf(kt_to_metric(150)) == 77
