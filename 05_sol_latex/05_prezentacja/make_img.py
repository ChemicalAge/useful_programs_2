import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':11,'mathtext.fontset':'cm'})
t=np.linspace(0,10,1000); w0=2*np.pi*0.5
fig,ax=plt.subplots(figsize=(5,3))
for g,l in [(0,'bez tłumienia'),(0.25,r'$\gamma=0{,}25$'),(0.8,r'$\gamma=0{,}8$')]:
    ax.plot(t,np.exp(-g*t)*np.cos(np.sqrt(w0**2-g**2)*t),label=l)
ax.set_xlabel('t [s]'); ax.set_ylabel('x(t)'); ax.legend(); ax.grid(alpha=.3); fig.tight_layout(); fig.savefig('img/oscylacje.png',dpi=200)
fig,ax=plt.subplots(figsize=(5,3)); w=np.linspace(0,2,500)
for g in (0.1,0.2,0.4): ax.plot(w,1/np.sqrt((1-w**2)**2+(2*g*w)**2),label=rf'$\gamma/\omega_0={g}$')
ax.set_xlabel(r'$\omega/\omega_0$'); ax.set_ylabel(r'$A/A_{\rm stat}$'); ax.legend(); ax.grid(alpha=.3); fig.tight_layout(); fig.savefig('img/rezonans.png',dpi=200)
