import pandas as pd

def main():
    Data={
        "Name":["Amit","Sagar","pooja"],
        "Math":[85,90,78],
        "Science":[92,88,80],
        "English":[75,85,82]
    }

    df=pd.DataFrame(Data)

    # Replace pooja with puja
    df["Name"]=df["Name"].replace("pooja","puja")

    print(df)
    

if __name__=="__main__":
    main()