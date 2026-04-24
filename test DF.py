import numpy as np
import matplotlib.pyplot as plt
#so dau la chi truoc,so t2 la chi sau, so t3 de phan loai
dataset=np.array([
    [1,1,0], [2,1,0], [3,1,0], [4,1,0],
    [1,2,0], [2,2,0], [3,2,0], [4,2,0],
    [1,3,1], [2,3,1], [3,3,0], [4,3,0],
    [1,4,1], [2,4,1], [3,4,0], [4,4,0],
    [1,5,0], [2,5,0], [3,5,0], [4,5,0],
    [1,6,0], [2,6,0], [3,6,0], [4,6,0],
])
#split dataset into 2 groups
group_a=dataset[dataset[:,2]==0]
group_b=dataset[dataset[:,2]==1]
#Draw group a with color blue
plt.scatter(group_a[:,0],group_a[:,1],color='blue',s=100,label='GROUP A')
#Draw group b with a color red
plt.scatter(group_b[:,0],group_b[:,1],color='red',s=100,label='GROUP B')
#Show the plot
plt.title("Mouse Dataset")
plt.xlabel("Front legs' length")
plt.ylabel("Back legs' length")
plt.legend()
plt.show()
from sklearn.tree import DecisionTreeClassifier,plot_tree
#create inputs and labels
X=dataset[:,:2]
Y=dataset[:,2]
#create a decision tree object
decision_tree=DecisionTreeClassifier(criterion='gini')
decision_tree.fit(X,Y)
# Plot the tree
plt.figure(figsize=(12,6))
plt.subplot(1, 2, 2)
plot_tree(decision_tree, fontsize=10)

# Draw group a with color blue
plt.subplot(1, 2, 1)
plt.scatter(group_a[:, 0], group_a[:, 1], color='blue', s=100, label='Group A')

# Draw group b with color red
plt.scatter(group_b[:, 0], group_b[:, 1], color='red', s=100, label='Group B')

# Show the plot
plt.title("Mouse Dataset")
plt.xlabel("Front legs' length")
plt.ylabel("Back legs' length")
plt.legend()
plt.show()