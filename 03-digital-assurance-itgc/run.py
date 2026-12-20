
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, os, json
rng=np.random.default_rng(42)
os.makedirs("outputs",exist_ok=True)

n=1800
systems=["ERP","Payroll","Treasury","CRM","Cloud IAM","Procurement"]
df=pd.DataFrame({"grant_id":[f"G{i:05d}" for i in range(n)],"employee":rng.integers(100,650,n),"system":rng.choice(systems,n),"role":rng.choice(["Admin","Approver","Creator","Viewer","Superuser"],n,p=[.12,.22,.28,.30,.08]),"last_login_days":np.minimum(rng.exponential(45,n),400).astype(int),"terminated":rng.random(n)<.04,"mfa":rng.random(n)<.86})
df["sod_conflict"]=(df.role.isin(["Admin","Superuser"]))&(df.system.isin(["ERP","Payroll","Treasury","Procurement"]))
df["stale"]=df.last_login_days>90
df["failure"]=df.sod_conflict|df.stale|df.terminated|(~df.mfa)
df.to_csv("outputs/synthetic_itgc_grants.csv",index=False)
by=df.groupby("system").agg(grants=("grant_id","count"),failures=("failure","sum"),failure_rate=("failure","mean")).sort_values("failure_rate",ascending=False)
metrics={"grants":int(n),"failure_rate":round(float(df.failure.mean()),4),"sod_conflicts":int(df.sod_conflict.sum()),"stale_access":int(df.stale.sum()),"terminated_with_access":int(df.terminated.sum()),"no_mfa":int((~df.mfa).sum()),"worst_system":str(by.index[0]),"worst_failure_rate":round(float(by.failure_rate.iloc[0]),4)}
json.dump(metrics,open("outputs/metrics.json","w"),indent=2)
by.to_csv("outputs/system_controls.csv")
plt.figure(figsize=(8,4)); (by.failure_rate*100).plot(kind="bar"); plt.ylabel("Failure %"); plt.title("ITGC failure rate by system (synthetic)"); plt.tight_layout(); plt.savefig("outputs/chart.png",dpi=160)
print(metrics)
