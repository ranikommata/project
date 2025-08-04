# pip install pandas
import pandas as pd 
data={
    "stuid":[101,102,103,104,105],
    "name":["a","b","c","d","e"],
    "age":[20,21,19,22,20],
    "dept":["CSE","IT","CSE","IT","ECE"],
    "marks":[88,76,55,95,74],
    "passed":[True,True,False,True,True]
}
df=pd.DataFrame(data)
print(df)
print(df.head(3))
print(df.tail(2))
# print(df[df['passed']==True])
filter=df[df['passed']==True]
print(filter)
filter1=df[df['marks']>80]
print(filter1)

def get_grade(mark):
    if mark>=90:
        return "A+"
    elif mark>=80 and mark<90:
        return "A"
    elif mark>=70 and mark<80:
        return "B"
    elif mark>=60 and mark<70:
        return "C"
    else:
        return "F"
print(df['age'])
df['grade']=df['marks'].apply(get_grade)
print(df)

def study_year(age):
    if age>=22:
        return " 3rd "
    elif age>=21:
        return "2nd"
    else:
        return " 1st "
df['year']=df['age'].apply(study_year)
print(df)

# sort based on column
df1=df.sort_values(by="marks",ascending=False)
print(df1)

# groupby
df2=df.groupby('dept')['marks'].mean()
print(df2)

df2=filter.groupby('dept')['marks'].mean()
print(df2)

df2=filter.groupby('dept')['marks'].max()
print(df2)

# groupby and print all records based on dept 
df3=df.groupby('dept')
sorted_dept=sorted(df3.groups.keys())
print(sorted_dept)

for dept in sorted_dept:
    print(f"\n----{dept} Department")
    print(df3.get_group(dept))

f1=df[(df['dept']=="CSE") & (df['marks']>70)]
print(f1)

df["dob"]=pd.to_datetime(["2025-07-31","2005-12-06","2003-12-10","2001-06-30","2005-09-30"])
print(df)

df['birthyear']=df['dob'].dt.year
df['birthmonth']=df['dob'].dt.month
df['birthday']=df['dob'].dt.day
print(df)

df.to_csv('output.csv',index=False)