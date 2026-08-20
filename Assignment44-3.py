import pandas as pd

def main():
    Data={
        "Name":["Amit","Sagar","pooja"],
        "Math":[85,90,78],
        "Science":[92,88,80],
        "English":[75,85,82]
    }

    df=pd.DataFrame(Data)

    # add Total columns
    df["Total"]=df["Math"]+df["Science"]+df["English"]
    print(df)
    

if __name__=="__main__":
    main()