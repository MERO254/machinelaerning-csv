import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

#line graph plot
plt.plot([1,2,3,4],[5,6,7,8])
plt.title('numeric plot graph')
plt.xlabel("first numers")
plt.ylabel("second numbers")
plt.show()

#histogram
data = np.random.randn(1000)
plt.hist(data, bins = 20)
plt.title("first histogram")
plt.show()

#scatter plot

x = np.random.randn(20)
y = np.random.randn(20)

plt.scatter(x,y)
plt.title("scatter plot")
plt.xlabel("x")
plt.ylabel("y")
plt.show()

#seaborn
sns.lineplot(x=[1,2,3,4],y=[5,6,7,8])
plt.title("sea borm plot")
plt.show()

#histogram with kde

sns.histplot(data, bins = 20, kde = True)
plt.show()

