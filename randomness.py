import random
import matplotlib.pyplot as plt
import numpy as np
print(random.choice(range(1,7)))
rolls=[]
for k in range(1000000):
    rolls.append(random.choice(range(1,7)))
plt.hist(rolls, bins=np.linspace(0.5,6.5,7))
x = np.random.random((3,2,3))
print(np.sum(x, axis=2))

xy = np.sum(np.random.randint(1,7,(100,10)), axis=0)
print(xy)