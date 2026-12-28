from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.metrics import adjusted_rand_score
root=Path(__file__).resolve().parent
def table(name):return pd.read_csv(root/'Shop/results'/(name+'.csv'))
d=pd.read_csv(root/'data/retail_transactions_demo.csv').dropna()
d=d[(d.Country=='United Kingdom')&~d.InvoiceNo.str.startswith('C')&(d.Quantity>0)&(d.UnitPrice>0)]
b=pd.crosstab(d.InvoiceNo,d.Description)>0
m=pd.crosstab(d.CustomerID,d.Description)>0
r=table('rules')
f=table('features').set_index('CustomerID')
for i,t in r.iterrows():
    a=b[t.antecedents_str]
    z=b[t.consequents_str]
    conf=z[a].mean()
    assert np.allclose([(a&z).mean(),conf,conf/z.mean()],[t.support,t.confidence,t.lift])
    assert np.array_equal(f.iloc[:,i],m.loc[f.index,t.antecedents_str])
l=table('customers').set_index('CustomerID')
old=pd.read_csv(root/'results/customers.csv').set_index('CustomerID')
assert adjusted_rand_score(l.Cluster,old.loc[l.index,'group'])==1
assert len(l)==l.index.nunique()==96 and l.Cluster.value_counts().eq(24).all()
assert len(table('scores').groupby(['Top','Weight','RFM']))==8
assert np.isclose(l.M.sum(),(d.Quantity*d.UnitPrice).sum())
print('Đạt kiểm tra 18 luật, 96 khách, 8 cấu hình và tổng tiền.')
