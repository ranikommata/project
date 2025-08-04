  
def generate_recomendation(df):
    res=[]
    if df['usage_kwh'].mean()>0.1:
        res.append('consider using high-power devices')
    if df['usage_kwh'].max()>1:
        res.append('High voltages occured: Check your devices')
    return res