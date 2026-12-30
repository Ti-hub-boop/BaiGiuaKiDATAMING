"""Đối soát RFM từ giao dịch, tính thêm trung vị và thử đổi ngày chốt."""
from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
from threadpoolctl import threadpool_limits

here = Path(__file__).resolve().parent
root = here.parents[1] / 'HTTT' if (here.parents[1] / 'HTTT').exists() else here.parents[1] / 'FIT4112_HTTT_Shop_Cluster/HTTT'
raw = pd.read_csv(root/'data/retail_transactions_demo.csv', parse_dates=['InvoiceDate'])
d = raw.dropna().copy()
d = d[(d.Country=='United Kingdom') & ~d.InvoiceNo.astype(str).str.startswith('C') &
      (d.Quantity>0) & (d.UnitPrice>0)].copy()
d['M'] = d.Quantity * d.UnitPrice
g = d.groupby('CustomerID')
ref = d.InvoiceDate.max().normalize() + pd.Timedelta(days=1)
rfm = pd.DataFrame({'R':(ref-g.InvoiceDate.max().dt.normalize()).dt.days,
                    'F':g.InvoiceNo.nunique(),'M':g.M.sum()})
old = pd.read_csv(root/'results/customers.csv',index_col='CustomerID').sort_index()
pd.testing.assert_frame_equal(rfm,old[['R','F','M']],check_dtype=False,atol=1e-6)
def cluster(x):
    with threadpool_limits(1):
        return KMeans(n_clusters=4,n_init=30,random_state=42).fit_predict(StandardScaler().fit_transform(x))
later = rfm.copy()
later.R += 7
ari = adjusted_rand_score(cluster(rfm),cluster(later))
summary = rfm.groupby(old['group']).agg(['mean','median']).round(3)
summary.columns=['_'.join(pair) for pair in summary.columns]
summary['N']=old.groupby('group').size()
summary.to_csv(here/'RFM_Dat.csv')
print(f'Lọc {len(raw)} còn {len(d)} dòng. Ngày chốt {ref.date()}.')
print(f'{len(rfm)} khách, {rfm.F.sum()} hóa đơn, tổng {rfm.M.sum():.2f}.')
print(summary.to_string())
print(f'ARI khi dời ngày chốt 7 ngày và không phát sinh đơn mới: {ari:.4f}')
