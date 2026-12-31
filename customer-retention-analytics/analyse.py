import pandas as pd, numpy as np, sqlite3,json
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
d=pd.read_csv('lines.csv')
d['day']=pd.to_datetime(d.date.astype(int),unit='D',origin='1899-12-30').dt.strftime('%Y-%m-%d')
db=sqlite3.connect(':memory:')
d.to_sql('lines',db,index=False)
o=pd.read_sql(open('metrics.sql').read(),db,parse_dates=['day'])
print(len(d),len(o),o.day.min(),o.day.max())
assert o.invoice.is_unique
def snapshot(end):
    g=o[o.day<end].groupby('buyer')
    return pd.DataFrame(dict(days=(pd.Timestamp(end)-g.day.max()).dt.days,orders=g.size(),gross=g.sales.sum()))
def sample(end):
    x=snapshot(end)
    future=o[o.day.between(end,pd.Timestamp(end)+pd.Timedelta(days=89))]
    return np.log1p(x),~x.index.isin(future.buyer)
x,y=sample('2011-03-01')
v,w=sample('2011-09-01')
model=LogisticRegression().fit(x,y)
auc=roc_auc_score(w,model.predict_proba(v)[:,1])
baseline=roc_auc_score(w,v.days)
z=snapshot('2011-12-01')
z['cluster']=KMeans(4,n_init=20,random_state=42).fit_predict(StandardScaler().fit_transform(np.log1p(z)))
z['segment']=np.select([(z.days>90)&(z.gross>=z.gross.quantile(.8)),z.days>90,z.orders==1,z.orders>=5],['High value, inactive','Other inactive','Recent first order','Active regulars'],'Active repeat')
z.to_csv('customers.csv')
o['month']=o.day.dt.to_period('M')
o['first']=o.groupby('buyer').month.transform('min')
o['age']=o.month.astype(int)-o['first'].astype(int)
c=o.groupby(['first','age']).buyer.nunique().unstack(fill_value=0)
assert len(c)==24 and c[0].sum()==len(z)
rows=[[str(m),int(r[0]),*[round(100*a/r[0],1) for a in r.iloc[1:24-i]]] for i,(m,r) in enumerate(c.iterrows())]
pd.DataFrame([r+[None]*(25-len(r)) for r in rows],columns=['cohort','size']+['M'+str(i) for i in range(1,24)]).to_csv('retention.csv',index=False)
def profile(key):
    return [[str(k),len(a),round(a.gross.sum()),int(a.days.median()),float(a.orders.median())] for k,a in z.groupby(key)]
res=dict(n=len(z),repeat=round(100*(z.orders>1).mean(),1),gross=round(z.gross.sum()),top=round(100*z.gross.nlargest(int(np.ceil(len(z)*.2))).sum()/z.gross.sum(),1),segments=profile('segment'),clusters=profile('cluster'),auc=round(float(auc),3),base=round(float(baseline),3),test=len(w))
print(res)
res['rows']=rows
open('results.js','w').write('const data='+json.dumps(res,allow_nan=False))
