import openpyxl,collections,json,csv
w=openpyxl.load_workbook('source.xlsx',read_only=True,data_only=True)
def rows(n):
 it=w[n+'_data'].values;next(it);return it
orders={r[1]:(r[0],r[2]) for r in rows('Sales Order')}
products={r[0]:(r[-1],r[2]) for r in rows('Product')}
regions={r[0]:r[1] for r in rows('Sales Territory')}
groups=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0,0,0,0]))
seen=set();dates=[];unique=set()
with open('Sales.csv','w') as f:
 o=csv.writer(f);o.writerow('month channel region category product units sales cost price_gap'.split())
 for r in rows('Sales'):
  key,_,_,p,date,_,_,t,q,u,g,d,_,c,s=r
  assert not d and key not in seen
  seen.add(key);dates.append(date);ch,num=orders[key];unique.add(num);cat,prod=products[p];reg=regions[t];m=str(date)[:6];m=m[:4]+'-'+m[4:]
  o.writerow([m,ch,reg,cat,prod,q,s,c,round(g-s,5)])
  for k,v in [('Total','All'),('Channel',ch),('Category',cat),('Month',m),('Region',reg),('Product',prod),('Pricing','Gap above 0.01' if g-s>0.01 else 'No material gap')]:
   a=groups[k][v];a[0]+=s;a[1]+=c;a[2]+=g-s;a[3]+=q;a[4]+=1
assert len(seen)==len(orders)==121253
print(min(dates),max(dates),len(unique))
for k in ['Total','Channel','Category','Pricing']:
 print(k,[(v,round(a[0]),round(a[0]-a[1]),round(a[2])) for v,a in groups[k].items()])
json.dump(groups,open('summary.json','w'))
