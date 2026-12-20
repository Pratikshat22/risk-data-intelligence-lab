
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, os, json
rng=np.random.default_rng(42)
os.makedirs("outputs",exist_ok=True)

n=2400
reviewers=[f"R{i:02d}" for i in range(1,25)]
errors=["Missed adverse media","Weak source of funds","Sanctions name variant","Incomplete KYC docs","Wrong risk rating","Late escalation","No error"]
df=pd.DataFrame({"case_id":[f"AML{i:05d}" for i in range(n)],"reviewer":rng.choice(reviewers,n),"vendor":rng.choice(["Vendor A","Vendor B","In-house"],n,p=[.4,.35,.25]),"true_error":rng.choice(errors,n,p=[.14,.16,.10,.18,.12,.08,.22])})
# reviewer skill varies; observed label noisy
skill={r:rng.uniform(.72,.96) for r in reviewers}
df["observed_error"]=[t if rng.random()<skill[r] else rng.choice(errors) for t,r in zip(df.true_error,df.reviewer)]
df["qa_agree"]=df.true_error==df.observed_error
df["severity"]=df.true_error.map({"Missed adverse media":5,"Weak source of funds":4,"Sanctions name variant":5,"Incomplete KYC docs":3,"Wrong risk rating":4,"Late escalation":3,"No error":0})
df["rework_hours"]=np.where(df.qa_agree,0.2,df.severity*0.45)
df.to_csv("outputs/synthetic_aml_qa.csv",index=False)
by_rev=df.groupby("reviewer").agg(cases=("case_id","count"),agreement=("qa_agree","mean"),rework=("rework_hours","sum")).sort_values("agreement")
by_err=df[df.true_error!="No error"].groupby("true_error").agg(cases=("case_id","count"),agreement=("qa_agree","mean"),rework=("rework_hours","sum")).sort_values("rework",ascending=False)
metrics={"cases":int(n),"overall_agreement":round(float(df.qa_agree.mean()),4),"error_rate":round(float((df.true_error!="No error").mean()),4),"rework_hours":round(float(df.rework_hours.sum()),1),"weakest_reviewer":str(by_rev.index[0]),"weakest_agreement":round(float(by_rev.agreement.iloc[0]),4),"top_rework_error":str(by_err.index[0])}
json.dump(metrics,open("outputs/metrics.json","w"),indent=2)
by_rev.to_csv("outputs/reviewer_calibration.csv"); by_err.to_csv("outputs/error_taxonomy.csv")
plt.figure(figsize=(9,4)); by_err.rework.plot(kind="barh"); plt.title("Rework hours by AML error type (synthetic)"); plt.tight_layout(); plt.savefig("outputs/chart.png",dpi=160)
print(metrics)
