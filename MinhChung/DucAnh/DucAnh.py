"""Kiểm thử chuyển bộ lọc, bảng so sánh và đối chiếu giao diện với tệp nguồn."""
from pathlib import Path
import pandas as pd
from streamlit.testing.v1 import AppTest

here = Path(__file__).resolve().parent
root = (
    here.parents[1] / 'HTTT'
    if (here.parents[1] / 'HTTT').exists()
    else here.parents[1] / 'FIT4112_HTTT_Shop_Cluster/HTTT'
)
folder = root / 'Shop/results'
p = pd.read_csv(folder / 'profiles.csv')
t = pd.read_csv(folder / 'top_rules.csv')
d = pd.read_csv(folder / 'customers.csv')
s = pd.read_csv(folder / 'scores.csv')

app = AppTest.from_file(str(root / 'dashboard.py'), default_timeout=45).run()
assert not app.exception, f'App raised exception on load: {app.exception}'

seg_box = app.selectbox(key='segment_select')
assert set(seg_box.options) == set(p['Name']), 'Mismatch in segment options'

rows = []
for i in [0, 1, 2, 3, 0]:
    g = p.iloc[i]
    seg_box.select(g['Name']).run()
    assert not app.exception, f'Exception on selecting {g["Name"]}: {app.exception}'

    customers = d[d['Cluster'] == g['Cluster']]
    rules_expected = (
        t[t['Cluster'] == g['Cluster']]
        .sort_values(by='lift', ascending=False)
        .drop(columns='Cluster')
        .rename(
            columns={
                'antecedents_str': 'Đã mua',
                'consequents_str': 'Gợi ý',
                'Activation': 'Kích hoạt',
            }
        )
        .round(3)
    )

    # Kiểm tra bảng luật (dataframe[0]) khớp top_rules.csv đã sắp xếp theo lift giảm dần
    pd.testing.assert_frame_equal(
        app.dataframe[0].value.reset_index(drop=True),
        rules_expected.reset_index(drop=True),
        check_dtype=False,
    )
    # Kiểm tra bảng so sánh 4 cụm (dataframe[1]) có đủ 4 dòng
    assert len(app.dataframe[1].value) == len(p), 'Compare table should have 4 rows'
    # Kiểm tra bảng scores (dataframe[2]) khớp scores.csv
    assert len(app.dataframe[2].value) == len(s), 'Scores table row count mismatch'
    # Kiểm tra danh sách khách (dataframe[3]) khớp customers.csv theo cụm
    assert set(app.dataframe[3].value['CustomerID']) == set(customers['CustomerID'])

    # Kiểm tra offer và metric chính
    assert app.success[0].value == g['Offer']
    assert int(app.metric[0].value) == len(customers) == int(g['N'])
    assert app.metric[4].value == f"{customers['M'].sum() / d['M'].sum():.2%}"

    rows.append([g['Name'], len(customers), len(rules_expected), app.metric[4].value, g['Offer']])

df = pd.DataFrame(rows, columns=['Phân khúc', 'Khách', 'Luật', 'Tỷ trọng', 'Gợi ý'])
df.to_csv(here / 'Dashboard_DucAnh.csv', index=False, encoding='utf-8-sig')
print(df.to_string(index=False))
print('Đã đối chiếu bộ lọc, khách, tỷ trọng, luật, gợi ý, bảng so sánh và scores (gồm quay lại nhóm đầu tiên).')
