import numpy as np

# broadcasting allows numpy to perform operations on arrays with different shapes by vitually expanding dimensions so they match the larger array shape

array1=np.array([[1,2,3,4]])
array2=np.array([[1],[2],[3],[4]])

print (array1.shape)
print(array2.shape)


print (array1*array2)


# Aggregate function summarize data and typically return a single value

array=np.array([[1,2,3,4,5],[6,7,8,9,10],])
print(array)
print(np.sum(array))
print(np.mean(array))
print(np.std(array))  #standard deviation
print(np.var(array))
print(np.min(array))
print(np.max(array))
print(np.argmin(array))
print(np.argmax(array))

print(np.sum(array,axis=0)) #all column
print(np.sum(array,axis=1))#sum all rows




# filtering in numpy:refers to the process of selecting elements froman array that match a given condition
ages=np.array([[21,17,19,20,16,30,18,65],[39,22,15,99,18,19,20,21]])
print(ages)

teenagers=ages[ages<18] #gives one row
adults=ages[(ages>=18) & (ages<65)]
seniors=ages[ages>=65]
evens=ages[ages%2==0]

print(evens)
print(seniors)
print(adults)
print(teenagers)


# to preserve original shape
adults=np.where(ages>=18,ages,0)
print(adults)




# random number generations
rng=np.random.default_rng(seed=1) #gives same random number

                          
print(rng.integers(low=1,high=101,size=3)) #last element is exclusive
print(rng.integers(low=1,high=101,size=(3,4,1)))

np.random.seed(seed=1)
print(np.random.uniform())
print(np.random.uniform(low=-1,high=1,size=3))

# to shuffle the array
rng=np.random.default_rng()
array=np.array([1,2,3,4,5])
rng.shuffle(array)
print(array)

# to choose random element from a list
rng=np.random.default_rng()
fruits=np.array(["apple","orange","banana","coconut","pineapple"])
fruits= rng.choice(fruits,size=3)
print(fruits)