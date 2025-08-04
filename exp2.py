# ML -LinearRegression 
# pip install scikit-learn 
from sklearn.linear_model import LinearRegression
import numpy as np 
# train a dummy dataset 
x=np.array([1,2,3,4,5]).reshape(-1,1)
# print(x)
y=np.array([20,40,60,80,100])
model=LinearRegression().fit(x,y)
predicted=model.predict(np.array([6,7,8]).reshape(-1,1))
print(predicted) 