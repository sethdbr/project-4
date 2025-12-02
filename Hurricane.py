from fitting_functions import *
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
data = np.loadtxt("hurricane.txt", delimiter=",",dtype=str, skiprows=1)
pressure = data[:, 1].astype(float)#mB
wind = data[:, 2].astype(float)#kt
category = data[:,3].astype(str)
pres = []
speed = []
hoursW = []
hoursP = []
for num in pressure:
    pres.append((convertP(num.item()),"Pascals"))
    if len(hoursP) == 0:
        hoursP.append(0)
    else:
        hoursP.append(hoursP[-1] + 6)
for num in wind:
    speed.append((round(convertS(num.item())),"m/s"))
    if len(hoursW) == 0:
        hoursW.append(0)
    else:
        hoursW.append(hoursW[-1] + 6)

cat_map = {"TD": 0,"TS": 1,"H1": 2,"H2": 3,"H3": 4,"H4": 5,"H5": 6}
cat_numeric = []
for c in category:
    cat_numeric.append(cat_map[c])
cat_numeric = np.array(cat_numeric)

params_x, _ = curve_fit(linear, pressure, hoursP)
m,b = params_x
plt.figure()
scatter = plt.scatter(pressure,hoursP,c=cat_numeric,cmap='rainbow')
plt.xlabel("pressure in pascals")
plt.ylabel("meters per second")
plt.title("pressure versus Time")
cbar = plt.colorbar(scatter)
cbar.set_label("Hurricane Category")
plt.savefig("pressure_vs_time.png", dpi=300)

params_x, _ = curve_fit(linear, wind, hoursW)
m,b =  params_x
plt.figure()
scatter = plt.scatter(wind,hoursW,c=cat_numeric,cmap='rainbow')
plt.xlabel("wind speed in m/s")
plt.ylabel("meters per second")
plt.title("Wind speed versus Time")
cbar = plt.colorbar(scatter)
cbar.set_label("Hurricane Category")
plt.savefig("wind_vs_time.png", dpi=300)

params_x, _ = curve_fit(linear, wind, pressure)
m,b =  params_x
print(f"the equation of the Pressure Vs. Wind speed plot is : y = {m:.2}x + {b:.2f}")
plt.figure()
plt.scatter(wind,pressure)
plt.plot(wind, linear(wind,m,b))
plt.xlabel("wind speed")
plt.ylabel("pressure")
plt.title("Pressure versus Wind speed %")
plt.savefig("pressure_vs_wind.png", dpi=300)
plt.show()
