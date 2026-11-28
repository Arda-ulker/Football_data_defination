import matplotlib.pyplot as plt
from mplsoccer import Pitch,Sbopen
from statsbombpy import sb
import pandas as pd
pd.set_option('display.max_rows', None)

turnuvalar = sb.competitions()
print(turnuvalar[["competition_id", "competition_name", "season_id", "season_name"]])
print (turnuvalar.shape)
maclar = sb.matches(competition_id=55,season_id=282)
mac = maclar[(maclar.home_team =="Austria") & (maclar.away_team =="Turkey")]
print(mac[['match_id','match_date','home_score','away_score']])
olaylar = sb.events(match_id=3941022)
print(olaylar.shape)
print(olaylar['type'].value_counts())

maclar = sb.matches(competition_id=55,season_id=282)
mac = maclar[maclar["match_id"]==3941022]
#print (mac[['match_id','match_date','home_score','away_score']])
olaylar = sb.events(match_id=3941022)
print(olaylar['type'].value_counts())
print(olaylar.shape)
ilk_5_olay = olaylar['type'].value_counts().head(5)
print(ilk_5_olay)
paslar = olaylar[olaylar['type']=="Pass"]
paslar["isabetli"]=paslar["pass_outcome"].isna()
pas_futbolcular = paslar.groupby("player").agg(
    toplam_pas =("isabetli",'size'),
    isabetli_pas =('isabetli','sum')
)
pas_futbolcular['isabet_orani'] = (pas_futbolcular['isabetli_pas'] / pas_futbolcular['toplam_pas'] * 100).round(1)
ilk_5_pasorler = pas_futbolcular.sort_values(by='toplam_pas',ascending=False).head(5)
print(ilk_5_pasorler)
#Veri
parser = Sbopen()
df,related,freeze,tactics = parser.event(3941022)
team1,team2 = df.team_name.unique()
shots = df[(df.type_name == "Shot")&(df.team_name == team1)]
#Saha
pitch = Pitch(pitch_type='statsbomb',pitch_color='grass',line_color='white',stripe= True)
fig, ax = pitch.draw(figsize=[10,7])
#Cizim
gol = shots.outcome_name == 'Goal'
pitch.scatter(shots[gol].x,shots[gol].y,s = 200,c = 'gold', edgecolors = 'black', label = 'Gol', ax = ax)
pitch.scatter(shots[~gol].x,shots[~gol].y,s = 100,c ='red',alpha = 0.6, label = 'Sut', ax = ax)
ax.legend()
plt.show()
