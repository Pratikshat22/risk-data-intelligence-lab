
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, os, json
rng=np.random.default_rng(42)
os.makedirs("outputs",exist_ok=True)

n=5000
df=pd.DataFrame({"customer_id":rng.integers(1000,4200,n),"invoice_id":[f"INV{i:06d}" for i in range(n)],"revenue":rng.lognormal(9,1.1,n).round(2),"cost":rng.lognormal(8.4,1.0,n).round(2),"region":rng.choice(["North","South","East","West"],n),"channel":rng.choice(["Direct","Partner","Online"],n,p=[.5,.3,.2])})
df.loc[rng.choice(n,180,replace=False),"revenue"]*=rng.uniform(3,8,180)  # outliers
df.loc[rng.choice(n,120,replace=False),"customer_id"]=np.nan
dup=df.sample(150,random_state=1); df=pd.concat([df,dup],ignore_index=True)
df["margin"]=df.revenue-df.cost
df.to_csv("outputs/synthetic_deals_data.csv",index=False)
q1,q3=df.revenue.quantile([.25,.75]); iqr=q3-q1
outliers=df[(df.revenue>q3+1.5*iqr)|(df.revenue<q1-1.5*iqr)]
metrics={"rows":int(len(df)),"duplicate_invoices":int(df.duplicated("invoice_id").sum()),"missing_customer":int(df.customer_id.isna().sum()),"revenue_outliers":int(len(outliers)),"negative_margin":int((df.margin<0).sum()),"revenue_at_risk_inr_lakh":round(float(outliers.revenue.sum()/100000),2),"quality_score_pct":round(100*(1-(df.duplicated("invoice_id").sum()+df.customer_id.isna().sum()+len(outliers))/(3*len(df))),2)}
json.dump(metrics,open("outputs/metrics.json","w"),indent=2)
df.groupby("region").agg(revenue=("revenue","sum"),margin=("margin","sum"),rows=("invoice_id","count")).to_csv("outputs/region_summary.csv")
plt.figure(figsize=(8,4)); df.groupby("channel").margin.sum().plot(kind="bar"); plt.title("Margin by channel (synthetic deals data)"); plt.tight_layout(); plt.savefig("outputs/chart.png",dpi=160)
print(metrics)
