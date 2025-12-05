import pandas as pd
import numpy as np

df=pd.read_csv('marketing_campaign_data_messy.csv')
df.head(5)
df.shape[0]
df.shape[1]

df.info()

#headercleaning
print(list(df.columns))
df.columns=df.columns.str.strip().str.lower().str.replace(' ','_')
print('Fix Applied')
print(list(df.columns))

#type conversion and currency cleaning
dirty_spend_mask=df['spend'].astype(str).str.contains(r'\$')
print(df.loc[dirty_spend_mask,['spend','campaign_id']].head(3))
df['spend']=df['spend'].astype(str).str.replace(r'[^\d.-]','',regex=True)
df['spend']=pd.to_numeric(df['spend'])

#categorical typos (Fuzy logic)
print(df['channel'].unique())

clean_up_man={
    'Facebok':'Facebook',
    'Tik_Tok':'TikTok',
    'Insta_gram':'Instagram',
    'Gogle':'Google Ads',
    'E-mail':'Email',
    'nan':np.nan #holding the ghost value here 
    }

df['channel']=df['channel'].replace(clean_up_man)
print(df['channel'].unique())
print('Fix Applied')

#Handling mixed boolean values
print(df['active'].unique())
boolean_map={
    'Y':True,
    'Yes':True,
    '1':True,
    '0':False,
    'False':False,
    'No':False,
    'True':True
    }
df['active']=df['active'].replace(boolean_map)
print(df['active'].unique())
df['active']=df['active'].fillna(False).astype(bool)

#Date parsing
print(df['start_date'].dtype)
df['start_date']=pd.to_datetime(df['start_date'],errors='coerce')
df['end_date']=pd.to_datetime(df['end_date'],errors='coerce')
print(df['start_date'].dtype)

df=df.loc[:,~df.columns.duplicated()]
df.columns
#Logical Integrity
impossible_mask=df['clicks']>df['impressions']
print(df.loc[impossible_mask,['campaign_id','clicks','impressions']].head(3))

#Logical Integrity of start_date and end_date
time_travel_mask=df['start_date']>df['end_date']
print(df.loc[time_travel_mask,['start_date','end_date']].head(3))

df.loc[time_travel_mask,'end_date']=df.loc[time_travel_mask,'start_date']+pd.Timedelta(days=30)
print(df.loc[time_travel_mask,['start_date','end_date']].head(3))
print('Fix Applied')


#HANDLING OUTLIERS

Q1=df['spend'].quantile(0.25)
Q3=df['spend'].quantile(0.75)

IQR=Q3-Q1
upper_limt=Q3+ 3 * IQR
upper_limt
outlier_mask=df['spend'] > upper_limt
print(df.loc[outlier_mask,['campaign_id','spend']].head(3))
df.loc[outlier_mask,'spend']=upper_limt
print(df.loc[outlier_mask,['campaign_id','spend']].head(3))
print('Fix Applied')

#String Parsing
print(df['campaign_name'].head(5))

df['season']=df['campaign_name'].str.extract(r'Q\d_([^_]+)')
print(df[['campaign_name','season']].head(4))