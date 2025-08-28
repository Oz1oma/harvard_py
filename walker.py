import numpy as np
import matplotlib.pyplot as plt
delta_X = np.random.normal(0,1,(2,100))#random displacements
X_0=np.array([[0], [0]])#starting point to be concatenated with other array
X = np.concatenate((X_0,np.cumsum(delta_X, axis=1)), axis=1)#position of walker at any given time concatenated with initial position of the walker
print(delta_X)
print(X)
plt.plot(X[0],X[1],"gd-")
plt.show()