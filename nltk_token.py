#tokenization

# new= ' hi helo  im hemadro , im from gtkr'

# print(str(new).split())
# print(len(new))


# import nltk
# from nltk import word_tokenize
# nltk.download('punkt')
# text ="hello , im hemadri"
# token=word_tokenize(text)
# print(token)

# import nltk
# from nltk.tokenize import word_tokenize

# nltk.download("punkt")
# nltk.download("punkt_tab")

# text = "hello, im hemadri"
# tokens = word_tokenize(text)

# print(tokens)


# import numpy as np
# arr=np.array([10,20,30,40,50,60,70,])
# print(arr)

# import random
# name=["ram","raj","ramu","ramesh","nithin","manoj","jay","jaendra","srinu","srinuvas","mahesh"",naresh","suresh","vardhan","madhu","rohith"]
# print(len(name))
# subject=["maths","phy","chem","eng","lung1","lung2"]
# marks=[]

import pandas as pd
import random

name=["Shankar","Karthik","Hemadri","Madhukar","Shiva","Anjali","Pooja","Anuradha","Mahesh","Swathi"]
city=["Hyderabad","Chennai","Kochhi","Banglore","Mumbai","Delhi","Kolkatha","Pune","Vizak","Lakno"]
grade=["A","B","C","D"]

data=[]

for i in range(1,101):
    record={
        "Student_Id":i,
        "Name":random.choice(name),
        "Age":random.randint(18,25),
        "City":random.choice(city),
        "Marks":random.randint(45,100),
        "Grade":random.choice(grade)
    }
    data.append(record)

df=pd.DataFrame(data)
print(df.head(10))
print("Dataset created successfully")

text=df.to_string(index=False)
tokens=text.split()
print("Numeber of tokens in dataset:",len(tokens))