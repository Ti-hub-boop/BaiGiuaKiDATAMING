"""Độ ổn định theo seed và mức bao phủ của các bộ luật."""
from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score, adjusted_rand_score
from threadpoolctl import threadpool_limits

here = Path(__file__).resolve().parent
root = here.parents[1] / 'HTTT' if (here.parents[1] / 'HTTT').exists() else here.parents[1] / 'FIT4112_HTTT_Shop_Cluster/HTTT'
folder = root/'Shop/results'
x = pd.read_csv(folder/'features.csv',index_col='CustomerID')
ref = pd.read_csv(folder/'customers.csv',index_col='CustomerID').loc[x.index,'Cluster']
rows = []
with threadpool_limits(1):
    for n in [6,12,14,16,18]:
        X=x.iloc[:,:n].to_numpy()
        patterns=len(np.unique(X,axis=0))
        for k in range(2,min(10,patterns)+1):
            for seed in [7,42,101]:
                y=KMeans(n_clusters=k,n_init=20,random_state=seed).fit_predict(X)
                rows.append([n,k,seed,patterns,int((X.sum(axis=1)==0).sum()),
                             silhouette_score(X,y),adjusted_rand_score(ref,y),np.bincount(y).min()])
result=pd.DataFrame(rows,columns=['Top','K','Seed','Patterns','Zero','Silhouette','ARI_vs_18','MinSize'])
result.to_csv(here/'PhanCum_VietAnh.csv',index=False)
print(result.groupby(['Top','K']).agg({'Zero':'max','Silhouette':['mean','std'],'ARI_vs_18':'mean','MinSize':'min'}).round(4).to_string())
print('Phương sai giữ lại bởi 2 trục PCA của 18 luật: {:.2%}'.format(PCA(2).fit(x).explained_variance_ratio_.sum()))
print('Zero là số khách không bật luật nào. ARI so với nhãn 18 luật của nhóm.')
