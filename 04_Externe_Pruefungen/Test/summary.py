import pandas as pd
d=pd.concat([pd.read_csv(x+'.csv') for x in 'AB'])
assert len(d)==294
cols=d.columns[5:]
g=d.groupby(['group','fold','model'])[list(cols)].mean()
g.to_csv('Mittel.csv')
print(g.groupby(level=[0,2]).mean().round(2).to_string())
print(g.loc[(slice(None),slice(None),['Original','Maschine']),['length','qgap','m','repeat','near','types','single','new']].round(2))
for m in ['Maschine','Layout','OhneMutation','Zufall']:
 z=d[d.model==m].groupby(['group','fold'])[list(cols)]
 o=g.xs('Original',level=2)
 print(m,((o>=z.min())&(o<=z.max())).sum().to_list())
