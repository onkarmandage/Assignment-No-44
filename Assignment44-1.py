import pandas as pd

def main():
    Data={
        "Name":["Amit","Sagar","pooja"],
        "Math":[85,90,78],
        "Science":[92,88,80],
        "English":[75,85,82]
    }
    #create Dataframe
    df=pd.DataFrame(Data)

    #Display Dataframe
    print("Dataframe is :")
    print(df)

    #Display Shape of Dataframe
    print("Shape is :",df.shape)

    #Display columns in Dataframe
    print("columns :",df.columns.tolist)

    #Display data type of Dataframe
    print("Data type :")
    print(df.dtypes)

if __name__=="__main__":
    main()