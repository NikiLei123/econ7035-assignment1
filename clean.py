import sys
import pandas as pd

def main():
    input1 = sys.argv[1]
    input2 = sys.argv[2]
    output = sys.argv[3]

    df_contact = pd.read_csv(input1)
    df_other = pd.read_csv(input2)

    # 1. merge two files, keep only respondents in both files
    df = pd.merge(
        df_contact,
        df_other,
        left_on="respondent_id",
        right_on="id",
        how="inner"
    )

    # keep only one id column
    df = df.drop(columns=["id"])

    # 2. drop rows with missing values
    df = df.dropna()

    # 3. drop jobs containing 'insurance' or 'Insurance'
    df = df[~df["job"].str.contains("insurance", case=False)]

    # 4. print shape and save cleaned data
    print(df.shape) # print output shape for Task 3
    df.to_csv(output, index=False)

if __name__ == "__main__":
    main()