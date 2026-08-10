import numpy as np
import matplotlib.pyplot as plt
#coin toss

#an empty list
final_tails = []
#repeat a hunred times
for x in range(100) :
 #start the list with 0
    tails = [0]
 #flip coin 10 times
for x in range(10) :
    coin = np.random.randint(0,2)
    tails.append(tails[x] + coin)
    print(tails)


#distribution of random walks
all_walks = []

# Simulate random walk five times
for i in range(500) :

    # Code from before
    random_walk = [0]
    for x in range(100) :
        step = random_walk[-1]
        dice = np.random.randint(1,7)

        if dice <= 2:
            step = max(0, step - 1)
        elif dice <= 5:
            step = step + 1
        else:
            step = step + np.random.randint(1,7)
        if np.random.rand() <= 0.005 :
            step = 0
        random_walk.append(step)

    # Append random_walk to all_walks
    all_walks.append(random_walk)
#convert to a nupy array
np_aw = (np.array(all_walks))

#transpose switches the rows and columns
np_aw_t =(np.transpose(np_aw))

plt.plot(np_aw_t)
plt.grid(True)
plt.show()

# Select last row from np_aw_t: ends
ends = np_aw_t[-1]

# Plot histogram of ends, display plot
plt.hist(ends)
plt.show()