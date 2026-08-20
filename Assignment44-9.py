import pandas as pd
import numpy as np

def main():
    Data={
        "Name":["Amit","Sagar","pooja"],
        "Math":[np.nan,76,85],
        "Science":[91,np.nan,85]
    }

    df=pd.DataFrame(Data)
    df["Math"]=df["Math"].fillna(df["Math"].mean())
    df["Science"]=df["Science"].fillna(df["Science"].mean())

    print("After filling missing values")
    print(df)

    
    
if __name__=="__main__":
    main()