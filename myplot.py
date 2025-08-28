import numpy as np
import matplotlib.pyplot as plt
#plt.plot([0,1,4,9,16])
#plt.show()
x = np.linspace(0,10,20)
y = x**2.0
plt.plot(x,y,"go-", markersize=4, linewidth=2)
plt.show()