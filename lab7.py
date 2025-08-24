import numpy as np

print(f"square root of 16 = {np.sqrt(16)}")                                     
print(f"Ceil(4.3) = {np.ceil(4.3)}")                
print(f"Floor(4.7) = {np.floor(4.7)}")              
print(f"Round(4.567,2) = {np.round(4.567,2)}")      
print(f"Random int [1–10] = {np.random.randint(1,11)}") 
           
        

#Basics 
a = np.array([1,2,3,4,5])
print(f"Array a = {a}")                              

b = np.arange(10)
print(f"b = {b} | b[0] = {b[0]} | b[-1] = {b[-1]} | b[2:7] = {b[2:7]}")   

c = b.copy(); c[0]=99
print(f"Original b = {b} | Copy c = {c}")         

# Stacking 
x = np.array([[1,2],[3,4]]); y = np.array([[5,6],[7,8]])
print(f"Vertical stack:\n{np.vstack((x,y))}")      
print(f"Horizontal stack:\n{np.hstack((x,y))}")    
print(f"Reshape (4x1):\n{x.reshape(4,1)}")         

# Array Arithmetic 
arr1, arr2 = np.array([1,2,3]), np.array([4,5,6])
print(f"arr1+arr2 = {arr1+arr2}")                   
print(f"arr1*arr2 = {arr1*arr2}")                   
print(f"arr1^2 = {arr1**2}")                        

#  Broadcasting 
m = np.array([[1],[2],[3]]); n = np.array([10,20,30])
print(f"Broadcast m+n:\n{m+n}")                    

p, q = np.array([1,2,3]), np.array([4,5,6])
print(f"Concatenate = {np.concatenate((p,q))}")     
print(f"Reverse p = {p[::-1]}")                     
np.save("arr.npy", p); print(f"Loaded array = {np.load('arr.npy')}")   

# Random Matrix 
print(f"Random 3x3 matrix:\n{np.random.randint(1,100,(3,3))}")  

# Statistics
stats = np.array([10,20,30,40,50])
print(f"Mean = {np.mean(stats)}")                   
print(f"Median = {np.median(stats)}")               
print(f"Std Dev = {np.std(stats)}")                 

#Linear Algebra 
m1 = np.array([[1,2],[3,4]]); m2 = np.array([[5,6],[7,8]])
print(f"m1·m2 =\n{np.dot(m1,m2)}")                 
print(f"det(m1) = {np.linalg.det(m1)}")             
print(f"inv(m1) =\n{np.linalg.inv(m1)}")           
print(f"m1 ÷ m2 (element-wise) =\n{np.divide(m1,m2)}")  

# Solve linear equations: 2x + y = 5, x - y = 1
A = np.array([[2,1],[1,-1]]); B = np.array([5,1])
sol = np.linalg.solve(A,B)
print(f"Solution [x,y] = {sol}")                    
