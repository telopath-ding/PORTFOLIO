from pathlib import Path
import matplotlib.pyplot as plt, numpy as np
A=Path('/mnt/data/bee_portfolio_site/assets'); A.mkdir(exist_ok=True)
def svg(name, body, w=900,h=340):
    (A/name).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="100%" height="100%" fill="#fbfcfd"/><g fill="none" stroke="#20394b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>''')
def txt(x,y,s,size=20,anchor='middle',fill='#20394b'):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-family="Arial,sans-serif" font-size="{size}" text-anchor="{anchor}">{s}</text>'
def resistor(x1,y1,x2,y2,label):
    # horizontal only
    pts=[(x1,y1),(x1+12,y1)]
    n=8; dx=(x2-x1-24)/n
    for i in range(n): pts.append((x1+12+(i+1)*dx,y1+(-12 if i%2==0 else 12)))
    pts += [(x2-12,y1),(x2,y1)]
    return '<polyline points="'+' '.join(f'{x},{y}' for x,y in pts)+'"/>'+txt((x1+x2)/2,y1-23,label,18)
def vertical_res(x,y1,y2,label):
    pts=[(x,y1),(x,y1+12)]; n=8; dy=(y2-y1-24)/n
    for i in range(n): pts.append((x+(-12 if i%2==0 else 12),y1+12+(i+1)*dy))
    pts += [(x,y2-12),(x,y2)]
    return '<polyline points="'+' '.join(f'{a},{b}' for a,b in pts)+'"/>'+txt(x+34,(y1+y2)/2,label,18,'start')
# DC bridge topological schematic as nodes and components
b=''
# bridge diamond
b += '<path d="M130 165 L330 55 L530 165 L330 275 Z M330 55 L330 275 M530 165 L680 165 L680 275 L130 275 L130 165"/>'
# resistors in bridge segments with labels positioned near segments
b += '<path d="M130 165 L190 132 M260 94 L330 55 M330 55 L390 88 M470 132 L530 165 M130 165 L200 185 M270 220 L330 275 M330 275 L400 238 M470 202 L530 165 M330 55 L330 105 M330 225 L330 275"/>'
# better zigzags over segments omitted, annotate resistor labels
b += txt(210,100,'R1 559Ω',17)+txt(450,100,'R2 607Ω',17)+txt(350,166,'R3 788Ω',17,'start')+txt(200,220,'R4 764Ω',17)+txt(450,220,'R5 153Ω',17)+txt(590,145,'R6 342Ω',17)+txt(410,310,'R7 335Ω',17)
b += txt(130,145,'A',19)+txt(330,35,'B',19)+txt(550,165,'C',19,'start')+txt(330,300,'D',19)+txt(110,300,'E',19)+txt(700,300,'F',19,'start')+txt(65,175,'9.1 V',20)
svg('dc-bridge.svg',b)
# schematic simplified bridge
b=''
b += '<path d="M100 170 L100 80 L210 80 M320 80 L430 80 M540 80 L650 80 L650 250 L100 250 L100 170 M210 80 L320 80 M430 80 L540 80 M320 80 L320 250 M100 170 L210 170 M210 170 L320 250 M320 250 L430 170 M430 170 L650 170"/>'
b += txt(100,150,'V1 9.1V',17,'start')+txt(265,62,'R1 559Ω',16)+txt(485,62,'R2 607Ω',16)+txt(340,145,'R3 788Ω',16,'start')+txt(155,158,'R4 764Ω',16)+txt(500,158,'R5 153Ω',16)+txt(675,205,'R6 342Ω',16,'start')+txt(380,285,'R7 335Ω',16)
svg('dc-bridge-schematic.svg',b)
# ladder diagram and schematic
b='<path d="M100 100 L210 100 L320 100 L430 100 L540 100 L650 100 L650 260 L100 260 Z M210 100 L210 260 M430 100 L430 260 M650 100 L650 260"/>'
b+=txt(100,80,'17.2 V',18)+txt(265,80,'R1 559Ω',17)+txt(375,80,'R3 788Ω',17)+txt(595,80,'R5 153Ω',17)+txt(245,175,'R2 607Ω',17,'start')+txt(465,175,'R4 764Ω',17,'start')+txt(685,175,'R6 342Ω',17,'start')+txt(210,290,'D',16)+txt(430,290,'E',16)+txt(650,290,'F',16)
svg('dc-ladder.svg',b)
svg('dc-ladder-schematic.svg',b)
# AC circuits
b='<path d="M120 170 L120 90 L260 90 M390 90 L510 90 M640 90 L760 90 L760 250 L120 250 L120 170"/><circle cx="120" cy="170" r="27"/><path d="M105 170 Q112 150 120 170 T135 170"/>'
b+=txt(120,220,'25.8 Vpk',16)+txt(325,70,'R = 368Ω',18)+txt(575,70,'L = 235mH',18)+txt(780,180,'C = 98µF',18,'start')
svg('rlc.svg',b)
b='<path d="M120 170 L120 90 L260 90 M390 90 L510 90 M640 90 L760 90 L760 250 L120 250 L120 170"/><circle cx="120" cy="170" r="27"/><path d="M105 170 Q112 150 120 170 T135 170 M260 78 L270 102 L280 78 L290 102 L300 78 L310 102 L320 78 L330 102 L340 78 L350 102 L360 78 L370 102 L380 78 M510 90 C520 50 540 50 550 90 C560 130 580 130 590 90 C600 50 620 50 630 90 M745 155 L775 155 M745 175 L775 175"/>'
b+=txt(120,220,'25.8 Vpk',16)+txt(320,70,'R = 368Ω',18)+txt(570,70,'L = 235mH',18)+txt(790,190,'C = 98µF',18,'start')
svg('rlc-schematic.svg',b)
b='<path d="M120 170 L120 90 L280 90 M420 90 L580 90 L760 90 L760 250 L120 250 L120 170"/><circle cx="120" cy="170" r="27"/><path d="M105 170 Q112 150 120 170 T135 170 M280 78 L290 102 L300 78 L310 102 L320 78 L330 102 L340 78 L350 102 L360 78 L370 102 L380 78 L390 102 L400 78 L410 102 M580 90 C590 50 610 50 620 90 C630 130 650 130 660 90 C670 50 690 50 700 90"/>'
b+=txt(120,220,'52.9 Vpk',16)+txt(350,70,'R = 953Ω',18)+txt(640,70,'L = 522mH',18)
svg('rl.svg',b)
svg('rl-schematic.svg',b)
# waveforms via matplotlib
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9})
def save_dc(name, currents, labels):
    t=np.linspace(0,1,200)
    fig,ax=plt.subplots(figsize=(9,2.8))
    for y,l in zip(currents,labels): ax.plot(t,np.full_like(t,y),label=l)
    ax.set_xlabel('Time (s)');ax.set_ylabel('Current (mA)');ax.set_title('Steady-state DC branch currents');ax.grid(True,alpha=.25);ax.legend(ncol=4,frameon=False);fig.tight_layout();fig.savefig(A/name,format='svg');plt.close(fig)
save_dc('dc1-waveforms.svg',[3.848,2.732,1.117,3.967,5.084,7.815],['I1','I2','I3','I4','I5','I6 = I7'])
save_dc('dc2-waveforms.svg',[18.131,11.639,6.491,2.552,3.939],['Supply','IR2','IR3','IR4','IR5 = IR6'])
def acplots(prefix, R,L,C=None,Vm=1,f=50,Im=None,phi=None):
    w=2*np.pi*f;t=np.linspace(0,.06,1200);Xl=w*L
    if C:
        Xc=1/(w*C);X=Xl-Xc;Z=np.hypot(R,X);phi=np.arctan2(X,R);I=Vm/Z
        i=I*np.sin(w*t-phi);v=Vm*np.sin(w*t);vr=I*R*np.sin(w*t-phi);vl=I*Xl*np.sin(w*t-phi+np.pi/2);vc=-I*Xc*np.sin(w*t-phi-np.pi/2)
        title='Series RLC steady-state waveforms'; comp=[('Source voltage',v),('Current (scaled)',i*R),('V_R',vr),('V_L',vl),('V_C',vc)]
    else:
        Z=np.hypot(R,Xl);phi=np.arctan2(Xl,R);I=Vm/Z
        i=I*np.sin(w*t-phi);v=Vm*np.sin(w*t);vr=I*R*np.sin(w*t-phi);vl=I*Xl*np.sin(w*t-phi+np.pi/2)
        title='Series RL steady-state waveforms';comp=[('Source voltage',v),('Current (scaled)',i*R),('V_R',vr),('V_L',vl)]
    fig,ax=plt.subplots(figsize=(9,3.0))
    for label,y in comp: ax.plot(t*1000,y,label=label)
    ax.set_xlabel('Time (ms)');ax.set_ylabel('Instantaneous value (scaled units)');ax.set_title(title);ax.grid(True,alpha=.25);ax.legend(ncol=3,frameon=False);fig.tight_layout();fig.savefig(A/f'{prefix}-waveforms.svg',format='svg');plt.close(fig)
    # power waveform p= v*i using RMS-derived current amplitude
    p=v*i
    fig,ax=plt.subplots(figsize=(9,2.6));ax.plot(t*1000,p,label='Instantaneous power');ax.axhline(np.mean(p),linestyle='--',label=f'Average = {np.mean(p):.3f} W (scaled source)');ax.set_xlabel('Time (ms)');ax.set_ylabel('Power (W)');ax.set_title(title.replace('waveforms','instantaneous power'));ax.grid(True,alpha=.25);ax.legend(frameon=False);fig.tight_layout();fig.savefig(A/f'{prefix}-power.svg',format='svg');plt.close(fig)
# use actual Vm values and ohmic units for power plot
acplots('rlc',368,.235,98e-6,25.8,50)
acplots('rl',953,.522,None,52.9,50)
