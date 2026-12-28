from pathlib import Path
import streamlit as st
import pandas as pd
st.set_page_config(page_title='HTTT • Phân khúc mua kèm',layout='wide')
root=Path(__file__).resolve().parent/'Shop/results'
def read(name): return pd.read_csv(root/(name+'.csv'))
p=read('profiles')
st.caption('FIT4112   /   HTTT   •   DỮ LIỆU GIẢ LẬP')
st.title('Khách nào nên nhận gợi ý mua kèm?')
name=st.selectbox('Chọn phân khúc',p.Name)
g=p[p.Name==name].iloc[0]
st.subheader(f'{g.Cluster+1} · {name} / {g.English}')
st.write(g.Persona)
for col,(label,v) in zip(st.columns(5),[('Khách',g.N),('Ngày từ lần mua cuối',f'{g.R:.1f}'),('Đơn / khách',f'{g.F:.2f}'),('Chi / khách',f'{g.M:,.2f}'),('Tỷ trọng tiền',f'{g.Share:.2%}')]):
    col.metric(label,str(v))
st.success(g.Offer)
t=read('top_rules')
st.subheader('Luật được kích hoạt')
st.caption('Kích hoạt tính theo khách đã mua vế trái. Ba chỉ số luật tính trên toàn bộ 464 hóa đơn.')
st.dataframe(t[t.Cluster==g.Cluster].drop(columns='Cluster').rename(columns={'antecedents_str':'Đã mua','consequents_str':'Gợi ý','Activation':'Kích hoạt'}).round(3),hide_index=True)
st.image(str(root/'pca.png'))
with st.expander('So sánh cấu hình và xem danh sách khách'):
    st.dataframe(read('scores'))
    d=read('customers')
    st.dataframe(d[d.Cluster==g.Cluster])
