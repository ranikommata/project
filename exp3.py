import pandas as pd 
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt 
data={
    "hours_studied":[1,2,3,4,5,6,7,8,9,10,11,12],
    "marks_scored":[20,30,35,40,50,60,70,75,80,90,95,100]

}
df=pd.DataFrame(data)
# 2.prepare data for model 
x=df[['hours_studied']]
y=df['marks_scored']

#split data
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
# 4.Train LinearRegression Model
model=LinearRegression().fit(x_train,y_train)
#test and predict
new_data=pd.DataFrame([[11]],columns=['hours_studied'])
predicted=model.predict(new_data)
print(f"Predicted score is {predicted[0]:.2f}")
# visualize 
plt.scatter(x,y,color='blue',label="Actual data")
plt.plot(x,model.predict(x),color="red",label="Regression")
plt.xlabel="hours studied"
plt.ylabel="marks scored"
plt.legend()
plt.grid(True)
plt.show()
