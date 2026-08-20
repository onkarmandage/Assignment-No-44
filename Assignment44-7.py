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


    df["Total"]=df["Math"] + df["Science"] + df["English"]

    plt.bar(
        df["Name"],
        df["Total"],
        width=0.5,
        edgecolor="black",
        linewidth=1,
    )

    plt.title("Bar plot of student vs total mark :")
    plt.xlabel("Student Name")
    plt.ylabel("Total mark")

    plt.legend()
    plt.show()
    

if __name__=="__main__":
    main()