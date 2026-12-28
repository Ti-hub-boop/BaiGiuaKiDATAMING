from pathlib import Path
import numpy as np
import pandas as pd
from mlxtend.frequent_patterns import apriori, fpgrowth, association_rules
from cluster_library import RuleBasedCustomerClusterer
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import silhouette_score, adjusted_rand_score
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from threadpoolctl import threadpool_limits
import matplotlib.pyplot as plt
threadpool_limits(1)
root=Path(__file__).resolve().parent
out=root/'results'
out.mkdir(exist_ok=True)
def save(table,file):
    table.to_csv(out/(file+'.csv'),index=False,float_format='%.8f')
raw=pd.read_csv(root.parent/'data/retail_transactions_demo.csv',parse_dates=['InvoiceDate'])
d=raw[(raw.Country=='United Kingdom')&~raw.InvoiceNo.str.startswith('C')&(raw.Quantity>0)&(raw.UnitPrice>0)].dropna().copy()
d.CustomerID=d.CustomerID.astype(int).astype(str).str.zfill(6)
d['amount']=d.Quantity*d.UnitPrice
ref=d.InvoiceDate.max().normalize()+pd.Timedelta(days=1)
rfm=d.groupby('CustomerID').agg(R=('InvoiceDate',lambda s:(ref-s.max().normalize()).days),F=('InvoiceNo','nunique'),M=('amount','sum'))
basket=pd.crosstab(d.InvoiceNo,d.Description)>0
print(len(raw),len(d),len(basket),len(rfm),ref)
freq=apriori(basket,min_support=.03,use_colnames=True)
other=fpgrowth(basket,min_support=.03,use_colnames=True)
assert dict(zip(freq.itemsets,freq.support))==dict(zip(other.itemsets,other.support))
rules=association_rules(freq,metric='confidence',min_threshold=.2,num_itemsets=len(basket))
rules=rules[rules.lift>1].copy()
for col in ['antecedents','consequents']:
    rules[col+'_str']=rules[col].apply(lambda s:', '.join(sorted(s)))
rules=rules.sort_values(['lift','confidence','antecedents_str'],ascending=[False,False,True])[['antecedents_str','consequents_str','support','confidence','lift']].reset_index(drop=True)
print(rules.round(3).to_string())
save(rules,'rules')
c=RuleBasedCustomerClusterer(d)
assert c.build_customer_item_matrix().index.equals(rfm.index)
Z=StandardScaler().fit_transform(rfm)
rows=[]
models={}
for n in [6,len(rules)]:
    c.rules_df_=rules.head(n)
    for w in ['none','lift_x_conf']:
        A=c.build_rule_feature_matrix(weighting=w)
        for add in [False,True]:
            X=np.c_[A,Z] if add else A
            for k in range(2,min(10,len(np.unique(X,axis=0)))+1):
                y=KMeans(k,n_init=20,random_state=42).fit_predict(X)
                rows.append([n,w,add,k,silhouette_score(X,y),np.bincount(y).min()])
                models[n,w,add,k]=(X,y)
scores=pd.DataFrame(rows,columns=['Top','Weight','RFM','K','Silhouette','MinSize'])
save(scores,'scores')
print(scores.sort_values('Silhouette',ascending=False).drop_duplicates(['Top','Weight','RFM']))
X,y=models[len(rules),'none',False,4]
print(rfm.groupby(y).mean(),np.bincount(y))
print(c.customer_item_bool.groupby(y).mean().T)
# Cố định mã cụm theo sản phẩm đại diện, độc lập với số nhãn ngẫu nhiên.
anchors=['Snacks','Desk Organizer','Premium Bundle','Budget Snacks']
key=c.customer_item_bool[anchors].to_numpy().argmax(1)
assert adjusted_rand_score(y,key)==1
y=np.array([key[y==i][0] for i in y])
ward=AgglomerativeClustering(n_clusters=4).fit_predict(X)
old=pd.read_csv(root.parent/'results/customers.csv')
old.index=old.CustomerID.astype(int).astype(str).str.zfill(6)
ari=adjusted_rand_score(old.loc[rfm.index,'group'],y)
print('ARI so với RFM',ari,'Ward',silhouette_score(X,ward),adjusted_rand_score(y,ward))
pca=PCA(n_components=2)
xy=pca.fit_transform(X)
print('PCA',pca.explained_variance_ratio_)
labels=rfm.assign(Cluster=y,PC1=xy[:,0],PC2=xy[:,1])
save(labels.reset_index(),'customers')
save(pd.DataFrame(X,index=rfm.index,columns=['L%02d'%(j+1) for j in range(len(rules))]).reset_index(),'features')
profiles=rfm.groupby(y).mean()
profiles['N']=np.bincount(y)
profiles['Share']=profiles.M*profiles.N/rfm.M.sum()
profiles['Name']=['Ăn nhẹ và văn phòng phẩm','Sắp xếp bàn làm việc','Quà tặng cao cấp','Gia dụng tiết kiệm']
profiles['English']=['Study Snacks','Desk Organizers','Premium Gifts','Budget Households']
profiles['Persona']=['Mua gần đây, chi ít và từng chọn đồ ăn nhẹ cùng văn phòng phẩm.','Từng đặt nhiều đơn đồ dùng văn phòng nhưng đã lâu chưa quay lại.','Mua thường xuyên, chi cao cho quà và đồ trang trí.','Chi ít và đã vắng gần năm tháng, từng chọn hàng gia dụng và đồ ăn giá thấp.']
profiles['Offer']=['Gợi ý Stationery khi giỏ có Snacks và chưa có Stationery.','Gửi lời nhắc mua lại Office Essentials kèm Desk Organizer.','Khi khách chọn Luxury Decor, giới thiệu Premium Bundle kèm gói quà miễn phí.','Thử mã quay lại cho bộ Budget Snacks và Household Supplies, giới hạn một lần.']
save(profiles.rename_axis('Cluster').reset_index(),'profiles')
top=[]
for i in range(4):
    z=rules.assign(Cluster=i,Activation=X[y==i].mean(0))
    top.append(z[z.Activation>0].sort_values(['Activation','lift'],ascending=False).head(10))
save(pd.concat(top),'top_rules')
colors=['#087E82','#E27738','#3753A0','#9A4681']
fig,ax=plt.subplots(1,2,figsize=(11,4.4),layout='constrained')
for i in range(4):
    a,b=xy[y==i].mean(0)
    ax[0].scatter(*xy[y==i].T,color=colors[i],s=250)
    ax[0].text(a,b,str(i+1),ha='center',va='center',color='white',weight='bold')
ax[0].margins(.19)
ax[0].set(title='PCA  •  Mỗi điểm gồm 24 khách trùng tọa độ',xlabel='PC1',ylabel='PC2')
for j,(n,add) in enumerate([(6,False),(18,False),(18,True)]):
    s=scores[(scores.Top==n)&(scores.Weight=='none')&(scores.RFM==add)]
    ax[1].plot(s.K,s.Silhouette,'o-',color=colors[j],label=f'{n} luật'+(' + RFM' if add else ''))
ax[1].legend(frameon=False)
ax[1].set(title='K-Means  •  Luật nhị phân',xlabel='Số cụm K',ylabel='Silhouette',ylim=(0,1.08))
for a in ax:
    a.spines[['right','top']].set_visible(False)
    a.grid(alpha=.14)
fig.savefig(out/'pca.png',dpi=160)
plt.close(fig)
assert len(rfm)==96 and len(basket)==464 and np.isclose(profiles.Share.sum(),1)
assert (X.sum(1)>0).all() and len(rules)==18
assert np.array_equal(X[:,0],c.customer_item_bool.Snacks.to_numpy())
