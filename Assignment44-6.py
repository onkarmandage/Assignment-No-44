import pandas as pd

def main():
    Data={
        "Name":["Amit","Sagar","pooja"],
        "Math":[85,90,78],
        "Science":[92,88,80],
        "English":[75,85,82]
    }

    df=pd.DataFrame(Data)


    df["Total"]=df["Math"] + df["Science"] + df["English"]

    # Sort the Dataframe for total in desending order
    df=df.sort_values(by="Total",ascending=False)
    print(df)
    

if __name__=="__main__":
    main()