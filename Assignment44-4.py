import pandas as pd

def main():
    Data={
        "Name":["Amit","Sagar","pooja"],
        "Math":[85,90,78],
        "Science":[92,88,80],
        "English":[75,85,82]
    }

    df=pd.DataFrame(Data)

    # Displays Student Whos score more than 85
    print(df[df["Science"] > 85])
    

if __name__=="__main__":
    main()