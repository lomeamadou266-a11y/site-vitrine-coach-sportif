# python monter.py dossier_sources dossier_temporaire : monte les deux vidéos (images Pexels + images de Coach Lome)
import subprocess as sp,json,sys,os
from concurrent.futures import ThreadPoolExecutor as TP
SRC,TMP=sys.argv[1:3];ici=os.path.dirname(os.path.abspath(__file__));REP=json.load(open(ici+'/reperes.json'))
def t(n,r):  # instant de la voix d'origine -> instant dans la voix montée
    p=REP[n]
    for (a,b),(c,d) in zip(p,p[1:]):
        if a<=r<=c and c>a:return b+(r-a)*(d-b)/(c-a)
    return p[-1][1]
# (début dans la voix, image, départ dans le clip, position horizontale 0-1, texte, sous-texte)
ENT=[(0,'9365166',14.6,.42,'Nanga def ?','Yaa ngi ci jàmm ?'),(2.3,'8632782',0,.72,'Vos équipes restent *assises* toute la journée.',''),(4.7,'8632782',4.9,.68,'*Fatigue.*<br>*Stress.*<br>*Mal de dos.*',''),(7.6,'7971555',0,.8,'Et si le *sport* entrait dans votre programme ?',''),
(9.95,'8636275',1.3,.42,'*Entreprises*',''),(10.92,'15556052',2,.45,'*Hôtels*',''),(11.58,'6130562',4.6,.5,'*Hôpitaux*',''),(12.3,'3869649',0,.25,'Structures de *Kaolack*',''),(13.48,'coach',0,0,'Coach Lome se déplace chez vous.',''),
(15.3,'4820063',0,.3,'Réveil *musculaire*',''),(16.6,'4804787',3.3,.9,'*Renforcement*',''),(17.5,'14210302',0,.8,'Étirements',''),(18.25,'salle',0,.5,'Massage sportif',''),(19.3,'8636275',5.2,.4,'Une séance *adaptée* à vos équipes.',''),
(21.5,'salle2',0,.5,'10 ans d’expérience','Auxiliaire de la médecine du sport'),(24.9,'soleil',4,.5,'Danga bëgg def *sport ?*','Vous voulez faire du sport ?'),(26.6,'soleil',5.6,.5,'*Baax na !*','C’est bien !'),(27.5,'fin',0,0,'','')]
CDE=[(0,'soleil',0,.5,'Nanga def ?',''),(1.45,'coach',0,0,'Coach Lome vous attend au CDEPS de Kaolack.',''),(4.65,'4820063',0,.3,'Remise en *forme*',''),(5.9,'4804787',3.3,.9,'*Renforcement*',''),(6.7,'14210302',0,.8,'Étirements',''),(7.55,'7298451',0,.62,'Débutant ou confirmé, chacun à *son rythme.*',''),(10.8,'4820063',4.2,.3,'*Nank-nank !*','Doucement, petit à petit'),
(12.1,'4804787',7.4,.9,'Il vient aussi à *domicile.*','Vous préférez rester chez vous ?'),(15.3,'soleil',4,.5,'Danga bëgg def *sport ?*','Vous voulez faire du sport ?'),(16.9,'soleil',5.7,.5,'*Baax na !*','C’est bien !'),(17.8,'fin',0,0,'','')]
IMG={'7971555':'7971555.jpg','3869649':'3869649.jpg','14210302':'14210302.jpg','7298451':'7298451.jpg','salle':ici+'/../affiche/photo-salle.jpg','salle2':ici+'/../affiche/photo-salle.jpg'}
FILMS=[('entreprises',ENT,round(REP['entreprises'][-1][1]+2)),('cdeps',CDE,round(REP['cdeps'][-1][1]+2))]
json.dump([[n,[[x[4],x[5],x[1]] for x in s]] for n,s,_ in FILMS],open(TMP+'/textes.json','w'));sp.run(['node',ici+'/textes.js',TMP],check=True)
def seg(a):
    n,i,s,fin=a;r,im,ss,cx,tx,st=s[i];d=round((t(n,s[i+1][0]) if i+1<len(s) else fin)*30)-round((t(n,r) if i else 0)*30);D=d/30;sortie=f'{TMP}/{n}{i:02d}.mp4';txt=f'{TMP}/{n}{i:02d}.png'
    g='eq=contrast=1.05:saturation=1.08:brightness=-0.06'
    if im in('coach','fin'):inp=['-loop','1','-framerate','30','-t',str(D),'-i',f'{TMP}/{im}.png'];f=f"[0:v]scale=2160:3840,zoompan=z='1+0.03*on/{d}':x='iw-iw/zoom':y='ih-ih/zoom':d=1:s=1080x1920:fps=30" if im=='coach' else '[0:v]fps=30'
    elif im in IMG:
        p=IMG[im];p=p if p[0]=='/' else SRC+'/hd/'+p;y=.35 if im!='salle' else .12;z=f'1.02+0.07*on/{d}' if im!='salle' else f'1.35-0.08*on/{d}'
        inp=['-loop','1','-framerate','30','-t',str(D),'-i',p];f=f"[0:v]scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,crop=2160:3840:(iw-2160)*{cx}:0,zoompan=z='{z}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*{y}':d=1:s=1080x1920:fps=30,{g}"
    else:
        p=SRC+'/soleil.mp4' if im=='soleil' else f'{SRC}/vf/{im}.mp4';inp=['-ss',str(ss),'-i',p];f=f"[0:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920:(iw-1080)*{cx}:0,{g},tpad=stop_mode=clone:stop_duration=1"
    F=f+f",setsar=1,format=yuv420p[a];[1:v]format=rgba,fade=in:st=0.05:d=0.22:alpha=1[b];[a][b]overlay=x=0:y='26*pow(1-min(t/0.3,1),2)',format=yuv420p[v]"
    sp.run(['ffmpeg','-v','error','-y','-threads','2',*inp,'-loop','1','-framerate','30','-t',str(D),'-i',txt,'-filter_complex',F,'-map','[v]','-frames:v',str(d),'-r','30','-c:v','libx264','-preset','veryfast','-crf','20',sortie],check=True);return sortie
def film(a):
    n,s,fin=a;L=f'{TMP}/{n}.txt';open(L,'w').write(''.join(f"file '{TMP}/{n}{i:02d}.mp4'\n" for i in range(len(s))));m=f'{TMP}/{n}.wav'
    sp.run([sys.executable,ici+'/../videos-conseils/musique.py',m,str(fin),str(t(n,7.6)) if n=='entreprises' else '0'],check=True)
    A=f"[1:a]aformat=channel_layouts=stereo:sample_rates=48000,loudnorm=I=-15:TP=-2,aresample=48000,apad=whole_dur={fin},asplit[v][k];[2:a]volume=0.45[m];[m][k]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[d];[v][d]amix=inputs=2:normalize=0,alimiter=limit=0.84:level=false,atrim=0:{fin}[a]"
    sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',L,'-i',f'{ici}/voix-{n}.m4a','-i',m,'-filter_complex',A,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',f'{ici}/{n}-eal-fit.mp4'],check=True)
J=[(n,i,s,fin) for n,s,fin in FILMS for i in range(len(s))]
with TP(4) as e:list(e.map(seg,J));list(e.map(film,FILMS))
