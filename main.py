from statsbombpy import sb
import pandas as pd
pd.set_option('display.max_rows', None)


maclar = sb.matches(competition_id=55,season_id=282)
mac = maclar[(maclar.home_team =="Austria") & (maclar.away_team =="Turkey")]
print(mac[['match_id','match_date','home_score','away_score']])
olaylar = sb.events(match_id=3941022)
print(olaylar.shape)
print(olaylar['type'].value_counts())

