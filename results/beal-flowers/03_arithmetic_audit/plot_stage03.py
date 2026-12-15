#!/usr/bin/env python3
"""Render exact-model figures. Complex basin pixels are finite numerical samples."""
from pathlib import Path
import json
import math
from fractions import Fraction

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

ROOT = Path(__file__).resolve().parent
BG, PANEL, FG, MUTED = '#0c1220', '#111c2c', '#e8eff9', '#a4b6ca'
GOLD, MINT, BLUE, PINK = '#f0c66a', '#76dac6', '#80b8fa', '#ec96b1'


def style():
    plt.rcParams.update({'figure.facecolor':BG,'axes.facecolor':PANEL,
        'savefig.facecolor':BG,'text.color':FG,'axes.labelcolor':MUTED,
        'xtick.color':MUTED,'ytick.color':MUTED,'axes.edgecolor':'#344356',
        'font.family':'DejaVu Sans','font.size':10,'axes.titleweight':'bold'})


def basin(n, size=520, steps=60):
    xs,ys = np.linspace(-1.85,1.85,size),np.linspace(-1.65,1.65,size)
    z = xs[None,:]+1j*ys[:,None]
    roots = np.exp(2j*np.pi*np.arange(n)/n)
    labels = np.full(z.shape,-1,dtype=int)
    hit_step = np.zeros(z.shape,dtype=int)
    active = np.ones(z.shape,dtype=bool)
    with np.errstate(all='ignore'):
        for step in range(1,steps+1):
            ids = np.flatnonzero(active)
            if not len(ids):
                break
            a=z.flat[ids]
            nxt=((n-1)/n)*a+1/(n*a**(n-1))
            z.flat[ids]=nxt
            finite=np.isfinite(nxt)
            dist=np.abs(nxt[:,None]-roots[None,:])
            near=(np.min(dist,axis=1)<1e-7)&finite
            if np.any(near):
                labels.flat[ids[near]]=np.argmin(dist[near],axis=1)
                hit_step.flat[ids[near]]=step
            active.flat[ids[near|(~finite)]]=False
    palette=np.array([[118,218,198],[128,184,250],[240,198,106]])/255
    image=np.full((*z.shape,3),np.array([12,18,32])/255)
    for k in range(n):
        mask=labels==k
        shade=(0.27+0.73*np.exp(-hit_step[mask]/20))[:,None]
        image[mask]=palette[k]*shade
    return image,roots


def flower(ax,A,x,B,y,C,z,color,title):
    tau=np.linspace(-8,8,5001)
    v=(A**x*np.exp(1j*tau*x*math.log(A))+
       B**y*np.exp(1j*tau*y*math.log(B))-
       C**z*np.exp(1j*tau*z*math.log(C)))/(C**z)
    points=np.column_stack([v.real,v.imag])
    segments=np.stack([points[:-1],points[1:]],axis=1)
    lines=LineCollection(segments,colors=color,linewidths=0.55,alpha=0.48)
    ax.add_collection(lines)
    ax.autoscale_view()
    ax.scatter([0],[0],s=28,c=FG,zorder=5)
    ax.set_aspect('equal',adjustable='box')
    ax.set_title(title,loc='left',fontsize=11,pad=10)
    ax.set_xlabel('Re F(1+iτ) / Cᶻ')
    ax.set_ylabel('Im F(1+iτ) / Cᶻ')
    ax.text(.03,.04,'τ ∈ [−8, 8] · origin at τ = 0',transform=ax.transAxes,
            color=FG,fontsize=8,bbox={'facecolor':BG,'edgecolor':'none','alpha':.85})


def make_flowers():
    fig,axes=plt.subplots(2,2,figsize=(12,10),dpi=160)
    fig.subplots_adjust(top=.88,bottom=.09,hspace=.42,wspace=.24)
    fig.suptitle('BEAL FLOWERS · same formula, different arithmetic questions',
                 x=.07,y=.965,ha='left',fontsize=17,fontweight='bold')
    fig.text(.07,.925,'Complex Newton basins above; exponential flowers below. Finite plots do not certify arithmetic obstructions.',
             color=MUTED,fontsize=10)
    for ax,n in zip(axes[0],[2,3]):
        img,roots=basin(n)
        ax.imshow(img,extent=[-1.85,1.85,-1.65,1.65],origin='lower',interpolation='nearest')
        ax.scatter(roots.real,roots.imag,s=30,c=FG,edgecolor=BG,linewidth=1)
        ax.scatter([0],[0],s=38,facecolors='none',edgecolors=GOLD,linewidth=1)
        ax.set_title(f'g{n} over ℂ · Newton map for U{chr(0x00b2) if n==2 else chr(0x00b3)} − 1',
                     loc='left',fontsize=11,pad=10)
        ax.set_xlabel('Re U')
        ax.set_ylabel('Im U')
        ax.text(.03,.035,'At p = 11: good reduction; Berkovich Julia set = one Gauss point',
                transform=ax.transAxes,fontsize=7.8,color=FG,
                bbox={'facecolor':BG,'edgecolor':'none','alpha':.9})
    flower(axes[1,0],13,2,7,3,2,9,MINT,'13² + 7³ = 2⁹ · primitive exponent-2 control')
    flower(axes[1,1],3,3,6,3,3,5,GOLD,'3³ + 6³ = 3⁵ · common divisor 3')
    fig.text(.07,.025,'Both lower flowers are nonperiodic: closure cannot distinguish all common-divisor solutions.\n'
             'Upper images use the complex absolute value and are not pictures of a p-adic Berkovich space.',
             color=MUTED,fontsize=9,linespacing=1.5)
    fig.savefig(ROOT/'stage03_flowers.png')
    plt.close(fig)


def make_heights():
    results=json.loads((ROOT/'height_results.json').read_text())['controls']
    exact=json.loads((ROOT/'audit_exact_results.json').read_text())
    fig,axes=plt.subplots(1,2,figsize=(12,5.6),dpi=170)
    fig.subplots_adjust(top=.75,bottom=.2,wspace=.25,left=.075,right=.96)
    fig.suptitle('THE ARITHMETIC BEHIND THE FLOWER',x=.075,y=.95,ha='left',fontsize=18,fontweight='bold')
    fig.text(.075,.88,'Complex convergence can coexist with positive canonical height. Bounded p-adic motion can coexist with lift growth.',
             color=MUTED,fontsize=10)
    cases=[('primitive_exp2_actual',MINT,'(2,3), t = 169/512'),
           ('nonprimitive_3335_actual',GOLD,'(3,3), t = 1/9'),
           ('certified_four_cycle',BLUE,'t = −37/20 · four-cycle'),
           ('root_seed_collision',PINK,'(3,3), t = 1/2 · fixed seed')]
    ax=axes[0]
    for name,color,label in cases:
        rows=results[name]['rows']
        x=np.array([r['n'] for r in rows])
        y=np.array([r['h_over_d_to_n'] for r in rows])
        ax.plot(x,y,'o-',color=color,lw=1.5,ms=4,label=label)
        last=rows[-1]
        ax.errorbar(x[-1],y[-1],yerr=last['symbolic_error_bound_numeric_approx'],
                    color=color,capsize=5,elinewidth=1.5)
    ax.set_title('Global rational orbit heights',loc='left',fontsize=12)
    ax.set_xlabel('Exact iteration n')
    ax.set_ylabel('h(Nⁿ(w)) / dⁿ  (natural logarithm)')
    ax.set_ylim(-.08,3.1)
    ax.set_xticks(range(6))
    ax.grid(alpha=.12)
    ax.legend(loc='lower left',bbox_to_anchor=(0,1.09),ncol=2,fontsize=7.5,frameon=False)
    ax=axes[1]
    control=exact['green_checks'][1]
    steps=np.arange(1,5)
    rational=np.array(control['rational_lift_log_norm_base_p'])/(5.**steps)
    integral=np.array(control['integral_lift_log_norm_base_p'])/(5.**steps)
    ax.plot(steps,rational,'o-',color=MINT,label='rational-coefficient lift')
    ax.plot(steps,integral,'o-',color=GOLD,label='denominator-cleared lift')
    ax.axhline(-3/20,color=GOLD,ls=':',lw=1,label='integral-lift limit = −3/20')
    ax.set_title('Same affine orbit · two lift conventions',loc='left',fontsize=12)
    ax.set_xlabel('Exact iteration n')
    ax.set_ylabel('d⁻ⁿ log ‖Fⁿ(w,1)‖₁₁ / log 11')
    ax.set_xticks(steps)
    ax.set_ylim(-.23,.8)
    ax.grid(alpha=.12)
    ax.legend(loc='center right',fontsize=8,frameon=False)
    ax.text(.04,.88,'t = 5/11³, d = 5\nv₁₁(Nⁿ(w)) = −3 at every n ≥ 1',
            transform=ax.transAxes,color=FG,fontsize=9)
    fig.text(.075,.06,'Left: final error bars come from exact Bézout identities; plotted logarithms are approximate.\n'
             'Right: coefficients are exact. Local Green values depend on the lift; the global canonical height is unchanged.',
             color=MUTED,fontsize=9,linespacing=1.5)
    fig.savefig(ROOT/'stage03_heights.png')
    plt.close(fig)


def make_cycle():
    certificate=json.loads((ROOT/'cycle_certificate.json').read_text())
    boxes=certificate['intervals_I0_through_I4'][:4]
    pts=np.array([float((Fraction(b['lower'])+Fraction(b['upper']))/2) for b in boxes])
    fig,axes=plt.subplots(1,2,figsize=(11,5.6),dpi=170)
    fig.subplots_adjust(top=.76,bottom=.19,wspace=.25,left=.075,right=.96)
    fig.suptitle('A CERTIFIED FOUR-CYCLE · a faithful complex lift',
                 x=.075,y=.95,ha='left',fontsize=17,fontweight='bold')
    fig.text(.075,.88,'β(T) = 6T² − 8T³ + 3T⁴, t = −37/20. Exact rational intervals prove attraction and least period four.',
             color=MUTED,fontsize=10)
    def newton(t):
        return t-(((3*t-8)*t+6)*t*t+37/20)/(12*t*(1-t)**2)
    ax=axes[0]
    grid=np.linspace(-1.1,.52,2500)
    with np.errstate(all='ignore'):
        vals=newton(grid)
    vals[np.abs(vals)>2]=np.nan
    ax.plot(grid,vals,color=BLUE,lw=1.5,label='Nₜ(T)')
    ax.plot(grid,grid,color=MUTED,ls=':',lw=1,label='identity')
    for j in range(4):
        a,b=pts[j],pts[(j+1)%4]
        ax.plot([a,a,b],[a,b,b],color=MINT,lw=1.2,alpha=.9)
        ax.scatter([a],[b],s=32,c=GOLD,zorder=5)
    ax.set_xlim(-1.1,.52)
    ax.set_ylim(-1.1,.52)
    ax.set_aspect('equal')
    ax.set_title('Real input/output · four Newton steps',loc='left',fontsize=11)
    ax.set_xlabel('T')
    ax.set_ylabel('Nₜ(T)')
    ax.legend(loc='upper left',frameon=False,fontsize=8)
    ax.grid(alpha=.12)
    ax=axes[1]
    angle=np.linspace(0,2*np.pi,600)
    ax.plot(np.cos(angle),np.sin(angle),color=MUTED,ls=':',lw=1)
    lifted=(pts-1j)/(pts+1j)
    for j in range(4):
        a,b=lifted[j],lifted[(j+1)%4]
        ax.annotate('',xy=(b.real,b.imag),xytext=(a.real,a.imag),
                    arrowprops={'arrowstyle':'->','color':MINT,'lw':1.5,'shrinkA':8,'shrinkB':8})
        ax.scatter([a.real],[a.imag],s=48,c=GOLD,zorder=5)
        ax.text(a.real*1.13,a.imag*1.13,str(j+1),color=FG,ha='center',va='center',fontsize=10)
    ax.set_aspect('equal')
    ax.set_xlim(-1.28,1.28)
    ax.set_ylim(-1.28,1.28)
    ax.set_title('u = M(T) = (T − i)/(T + i)',loc='left',fontsize=11)
    ax.set_xlabel('Re u')
    ax.set_ylabel('Im u')
    ax.text(.97,.04,'M ∘ Nₜ ∘ M⁻¹\nsame cycle multiplier',ha='right',va='bottom',
            transform=ax.transAxes,color=MUTED,fontsize=9)
    ax.grid(alpha=.12)
    fig.text(.075,.055,'Contraction certificate: |λ| < 0.091199880374 < 1. Coordinates shown are approximate; verification uses exact fractions.\n'
             'This proves a non-root attractor in the chosen family. The complex lift preserves it; no Beal obstruction is asserted.',
             color=MUTED,fontsize=9,linespacing=1.5)
    fig.savefig(ROOT/'stage03_cycle.png')
    plt.close(fig)


if __name__ == '__main__':
    style()
    make_flowers()
    make_heights()
    make_cycle()
    print('Rendered stage03_flowers.png, stage03_heights.png, and stage03_cycle.png')
