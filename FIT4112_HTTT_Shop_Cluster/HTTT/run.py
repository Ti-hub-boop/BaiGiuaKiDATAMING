import os, matplotlib
matplotlib.use("Agg")
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.environ["OMP_NUM_THREADS"]="1"
import pandas as pd, numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
from mlxtend.frequent_patterns import apriori,fpgrowth,association_rules
from pathlib import Path
out=Path("results")
out.mkdir(exist_ok=True)
def clean(name):
    d=pd.read_csv('data/'+name+'.csv',parse_dates=['InvoiceDate'])
    x=d[(d.Country=='United Kingdom')&~d.InvoiceNo.str.startswith('C')&(d.Quantity>0)&(d.UnitPrice>0)].dropna().copy()
    print(name,len(d),len(x),x.InvoiceNo.nunique(),x.CustomerID.nunique(),x.InvoiceDate.min(),x.InvoiceDate.max(),x.duplicated().sum())
    return x
a=clean('transactions_demo')
b=pd.crosstab(a.InvoiceNo,a.Description)>0
print(b.sum())

import matplotlib.pyplot as plt
from IPython.display import display,Image
def save(name):
    plt.tight_layout()
    plt.savefig(out/name,dpi=160,bbox_inches='tight')
    plt.close()
    display(Image(filename=str(out/name),width=720))
b.to_csv(out/'basket.csv')
assert b.shape==(40,9)
def mine(fn,t):
    f=fn(b,min_support=t,use_colnames=True)
    r=association_rules(f,num_itemsets=len(b),metric='confidence',min_threshold=.60)
    return f,r
f,r=mine(apriori,.15)
def key(x): return ' + '.join(sorted(x))
def rules(r):
    return r.assign(A=r.antecedents.map(key),B=r.consequents.map(key)).set_index(['A','B'])[['support','confidence','lift']].sort_index()
rr=rules(r)
rr.to_csv(out/'rules.csv')
pairs=[('Bread','Tea'),('Cookies','Tea'),('Coffee','Milk'),('Eggs','Rice')]
table=rr.loc[pairs].copy()
table['nAB']=(table.support*len(b)).round().astype(int)
table['P(B)']=[b[j].mean() for i,j in pairs]
print(table.round(4))
assert np.allclose(table.lift,table.confidence/table['P(B)'])
plt.figure(figsize=(8,2.8))
bars=plt.barh([i+' → '+j for i,j in pairs],table.lift,color=['#8899a6','#8899a6','#097e80','#097e80'])
plt.bar_label(bars,fmt='%.2f',padding=5)
plt.axvline(1,color='#293450',ls='--')
plt.xlim(0,4.6)
plt.xlabel('Lift (1 = mức nền)')
save('lift.png')

ids=a.groupby('InvoiceNo').CustomerID.first().reindex(b.index)
rows=[]
for uid in ids[b.Eggs].unique():
    u=b[ids!=uid]
    prob=u.loc[u.Eggs,'Rice'].mean()
    rows.append([uid,len(u),u.Eggs.sum(),prob,prob/u.Rice.mean()])
loo=pd.DataFrame(rows,columns=['Bỏ khách','Số giỏ','Giỏ trứng','Confidence','Lift'])
print(loo)
loo.to_csv(out/'leave_one_out.csv',index=False)

d=clean('retail_transactions_demo')
d['amount']=d.Quantity*d.UnitPrice
ref=d.InvoiceDate.max().normalize()+pd.Timedelta(days=1)
z=d.groupby('CustomerID').agg(R=('InvoiceDate',lambda s:(ref-s.max().normalize()).days),F=('InvoiceNo','nunique'),M=('amount','sum'))
X=StandardScaler().fit_transform(z)

scores=[]
for k in [2,3,4]:
    c=KMeans(k,random_state=42,n_init=30).fit_predict(X)
    scores.append([k,silhouette_score(X,c)])
    print(k,z.groupby(c).mean().round(2))
print(scores)
pd.DataFrame(scores,columns=['k','silhouette']).to_csv(out/'scores.csv',index=False)
assert max(scores,key=lambda x:x[1])[0]==4
z['group']=c
profile=z.groupby('group').agg(N=('R','size'),R=('R','mean'),F=('F','mean'),M=('M','mean'),total=('M','sum'))
profile['share']=100*profile.total/z.M.sum()
print(profile.round(3))
assert profile.N.sum()==96 and np.isclose(profile.total.sum(),d.amount.sum())
profile.to_csv(out/'profiles.csv')
z.to_csv(out/'customers.csv')
plt.figure(figsize=(8,3.5))
for i,label in enumerate(['Mua gần, ít đơn','Từng mua thường xuyên','Giá trị cao','Vắng lâu, ít đơn']):
    g=z[z.group==i]
    plt.scatter(g.R,g.M,label=label,alpha=.75)
plt.yscale('log')
plt.xlabel('Số ngày từ lần mua cuối')
plt.ylabel('Tổng chi tiêu (thang log)')
plt.legend(fontsize=8)
save('rfm.png')