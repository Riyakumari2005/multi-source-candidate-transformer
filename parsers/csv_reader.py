import pandas as pd
def read_csv(path):
 d=pd.read_csv(path).iloc[0].to_dict();d["skills"]=[s.strip() for s in str(d["skills"]).split(",")];return d