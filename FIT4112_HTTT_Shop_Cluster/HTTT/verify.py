import pandas as pd, numpy as np
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
b=pd.read_csv('results/basket.csv')
assert len(b)==40 and b.Eggs.sum()==8 and b.Rice.sum()==10 and (b.Eggs & b.Rice).sum()==8
assert np.isclose(b.loc[b.Eggs,'Rice'].mean()/b.Rice.mean(),4)
a=pd.read_csv('results/leave_one_out.csv')
assert len(a)==3 and a.Confidence.eq(1).all()
print('Đạt • 40 giỏ, 8 giỏ trứng kèm gạo, lift 4. Bỏ lần lượt từng khách vẫn đạt confidence 100%.')
z=pd.read_csv('results/customers.csv')
q=pd.read_csv('results/profiles.csv')
assert len(z)==96 and z.F.sum()==464 and np.isclose(z.M.sum(),91652.48)
assert q.N.eq(24).all() and np.isclose(q.share.max(),82.1691677)
assert np.allclose(z.groupby('group')[['R','F','M']].mean(),q[['R','F','M']])
print('Đạt • 96 khách, 464 hóa đơn, 4 cụm khớp bảng khách. Tỷ trọng cao nhất 82,17%.')
