import pandas as pd


pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

try:
  
    try:
        df = pd.read_csv("personal_transactions.csv")
    except UnicodeDecodeError:
        df = pd.read_csv("personal_transactions.csv", encoding='latin1')

    print(" 資料欄位")
    print(df.columns.tolist())

    print("資料預覽 ")
    print(df.head())

    print("筆數 ")
    print(f"總筆數: {len(df)}")
    

    possible_cat_cols = [col for col in df.columns if 'cat' in col.lower() or 'type' in col.lower()]
    
    if possible_cat_cols:
        target_col = possible_cat_cols[0]
        
        print(df[target_col].value_counts().head(20)) 
    else:
        print("找不到明顯的 Category")

except FileNotFoundError:
    print("NAN")
