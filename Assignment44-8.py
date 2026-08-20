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

    # plot Amit mark across  all Subject
    Amit=df[df["Name"]=="Amit"].iloc[0]
    Subject=["Math","Science","English"]
    Marks=[Amit["Math"],Amit["Science"],Amit["English"]]

    plt.plot(
        Subject,
        Marks,
        marker="o"
        )

    plt.title("Amit mark across all Subject :")
    plt.xlabel("Subject")
    plt.ylabel("Marks")

    plt.show()
    
if __name__=="__main__":
    main()