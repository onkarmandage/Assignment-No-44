import pandas as pd
import matplotlib.pyplot as plt

def main():
    Data={
        "Name":["Amit","Sagar","pooja"],
        "Math":[85,90,78],
        "Science":[92,88,80],
        "English":[75,85,82]
    }

    df=pd.DataFrame(Data)

    #delete the English columns
    df= df.drop("English",axis=1)
    print(df)

    
if __name__=="__main__":
    main()