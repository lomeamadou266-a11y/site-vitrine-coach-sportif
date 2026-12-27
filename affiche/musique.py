# Musique originale de l'affiche animée : 120 bpm, 8 s. Usage : python3 musique.py sortie.wav
import sys,wave,numpy as np
R=48000;N=8*R;rng=np.random.default_rng(7);dry=np.zeros((N,2));mus=np.zeros((N,2))
T=lambda d:np.arange(int(d*R))/R
def put(b,s,at,g=1,pan=0):
    i=int(at*R);s=s[:max(0,N-i)];b[i:i+len(s),0]+=s*g*min(1,1-pan);b[i:i+len(s),1]+=s*g*min(1,1+pan)
def filt(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),len(x))
def kick():t=T(.38);return np.tanh(2*np.sin(2*np.pi*(48*t+110*.035*(1-np.exp(-t/.035))))*np.exp(-t/.13))
def clap():t=T(.25);e=sum(np.exp(-np.maximum(t-d,0)/.012)*(t>=d) for d in(0,.011,.022))*.5+np.exp(-t/.07)*.6;return filt(rng.normal(0,1,len(t))*e,900,6500)*.5
def hat(d=.03):t=T(.12);return filt(rng.normal(0,1,len(t))*np.exp(-t/d),6500,15000)*.6
def tom(f):t=T(.3);return np.sin(2*np.pi*(f*t+f*.02*(1-np.exp(-t/.03))))*np.exp(-t/.09)
def saw(f,t):return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,int(min(24,9000/f))+1))*.6
def bass(f,d):t=T(d);return np.tanh(1.6*filt(saw(f,t),25,520))*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.03)
def stab(fs,d,tau):
    t=T(d);x=sum(saw(f*c,t) for f in fs for c in(.996,1.004))/len(fs);return filt(x,180,3200)*np.minimum(1,t/.005)*np.exp(-t/tau)*np.minimum(1,(d-t)/.03)
def impact():t=T(1.4);return np.sin(2*np.pi*(38*t+3*(1-np.exp(-t/.06))))*np.exp(-t/.4)+filt(rng.normal(0,1,len(t))*np.exp(-t/.12),60,2500)*.4
def souffle(d):t=T(d);x=rng.normal(0,1,len(t));k=t/d;return (filt(x,300,1500)*(1-k)+filt(x,1500,9000)*k)*np.sin(np.pi*k**1.6)**2*.7
def ding(f):t=T(.7);return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.2*np.sin(2*np.pi*f*3.01*t))*np.exp(-t/.16)
A=[220,261.63,329.63];F=[174.61,220,261.63];G=[196,246.94,293.66]
# intro : logo
put(dry,impact(),0,.75);put(mus,stab([110,164.81,220,261.63],1.5,.6),0,.5)
for i in range(4):put(dry,hat(),.5+i*.25,.3)
put(dry,souffle(.9),1.05,.55)
for i,f in enumerate((150,130,110,90)):put(dry,tom(f),1.5+i*.125,.55,(-.4,-.1,.1,.4)[i])
# rythme 2 s -> 7,5 s
put(dry,impact(),2,.5);kicks=[]
for b in range(3):
    s=2+2*b
    kicks+=[s+x for x in(0,.75,1,1.5) if s+x<7.5]
    for x in(.5,1.5):
        if s+x<7.5:put(dry,clap(),s+x,.55)
    for q in range(16):
        x=s+q*.125
        if x<7.5:put(dry,hat(.06 if q%4==2 else .025),x,.34 if q%4==2 else .2,.25 if q%2 else -.25)
    for x,f in((.375,190),(.625,240),(1.25,190),(1.75,240),(1.875,190)):
        if s+x<7.5:put(dry,tom(f),s+x,.25,.35)
for k in kicks:put(dry,kick(),k,.85)
for s,ch,r in((2,A,55),(3,F,43.65),(4,G,49),(5,A,55),(6,F,43.65),(7,G,49)):
    for x in(0,.375,.625,.75):
        if s+x<7.5:put(mus,bass(r,.2),s+x,.5);put(mus,bass(r*2,.2),s+x,.18)
    for x in(0,.375,.75):
        if s+x<7.5:put(mus,stab(ch,.3,.12),s+x,.36)
# services et numéro
for i in range(5):put(dry,souffle(.2),2.85+i*.3,.3,-.5);put(dry,ding(880*2**([0,3,5,7,12][i]/12)),3.05+i*.3,.13)
for x in(5.3,5.9,6.5):put(dry,ding(1318.5),x,.16);put(dry,ding(1760),x+.08,.13)
# accord final
put(dry,impact(),7.5,.5);put(dry,kick(),7.5,.6);put(mus,stab([110]+A+[440],.5,.35),7.5,.6)
t=np.arange(N)/R;duck=np.ones(N)
for k in kicks:duck=np.minimum(duck,1-.55*np.exp(-np.maximum(t-k,0)/.09)*(t>=k))
x=dry+mus*duck[:,None]
for d,g in((.031,.12),(.047,.1),(.073,.07)):n=int(d*R);x[n:]+=x[:-n,::-1].copy()*g
x*=np.minimum(1,(8-t)/.12)[:,None];x=np.tanh(x/np.percentile(abs(x),99.5)*.95);x*=.84/abs(x).max()
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
