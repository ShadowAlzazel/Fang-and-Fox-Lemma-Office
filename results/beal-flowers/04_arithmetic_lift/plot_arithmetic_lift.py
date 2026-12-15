#!/usr/bin/env python3
"""Exact arithmetic annotations beside finite complex Newton-basin samples."""
from pathlib import Path
from fractions import Fraction
import math

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

from arithmetic_lift import analyze_parameter, prime_factorization

ROOT=Path(__file__).resolve().parent
BG,PANEL,FG,MUTED='#0c1321','#142237','#edf3fb','#afc0d4'
MINT,BLUE,GOLD,PINK,PURPLE='#90e1c8','#94bff6','#f0ce85','#f3a2b9','#baa9ee'


def style():
    plt.rcParams.update({'figure.facecolor':BG,'axes.facecolor':PANEL,
        'savefig.facecolor':BG,'text.color':FG,'axes.labelcolor':MUTED,
        'xtick.color':MUTED,'ytick.color':MUTED,'axes.edgecolor':'#354963',
        'font.family':'DejaVu Sans','font.size':10,'axes.titleweight':'bold'})


def beta33_basins(size=520,steps=70):
    """The same single numerical raster is reused for both third-exponent labels."""
    t=1331/51984
    coefficients=[6,-15,10,0,0,-t]
    roots=np.roots(coefficients)
    roots=roots[np.argsort(np.angle(roots-.5))]
    real=np.linspace(-1.1,2.1,size)
    imag=np.linspace(-1.4,1.4,size)
    z=real[None,:]+1j*imag[:,None]
    labels=np.full(z.shape,-1,dtype=int)
    when=np.zeros(z.shape,dtype=int)
    active=np.ones(z.shape,dtype=bool)
    with np.errstate(all='ignore'):
        for step in range(1,steps+1):
            ids=np.flatnonzero(active)
            if not len(ids):break
            w=z.flat[ids]
            derivative=30*w*w*(1-w)*(1-w)
            nxt=w-((((6*w-15)*w+10)*w*w*w-t)/derivative)
            finite=np.isfinite(nxt)&(np.abs(nxt)<1e8)
            distances=np.abs(nxt[:,None]-roots[None,:])
            near=finite&(np.min(distances,axis=1)<1e-7)
            if np.any(near):
                labels.flat[ids[near]]=np.argmin(distances[near],axis=1)
                when.flat[ids[near]]=step
            z.flat[ids]=nxt
            active.flat[ids[near|(~finite)]]=False
    palette=np.array([[144,225,200],[148,191,246],[240,206,133],[243,162,185],[186,169,238]])/255
    image=np.full((*z.shape,3),np.array([12,19,33])/255)
    for k in range(5):
        mask=labels==k
        shade=(.30+.70*np.exp(-when[mask]/26))[:,None]
        image[mask]=palette[k]*shade
    return image,roots


def valuation_tiles(ax,z):
    analysis=analyze_parameter('1331/51984',3,3,z)
    rows=[]
    for name,key,exponent in [('a','numerator',3),('b','complement',3),('c','denominator',z)]:
        for prime,valuation in prime_factorization(analysis['gates'][key]['integer']).items():
            rows.append((name,prime,valuation,exponent))
    for row,(name,prime,v,e) in enumerate(rows):
        good=(v % e)==0
        color=(MINT if name!='c' else BLUE) if good else PINK
        length=math.ceil(v/e)*e
        ax.text(-.28,row,f'p={prime} · {name}',ha='right',va='center',color=MUTED,fontsize=9)
        for cell in range(length):
            ax.add_patch(Rectangle((cell+.04,row-.25),.92,.5,
                facecolor=color if cell<v else PANEL,
                edgecolor=color,alpha=.8 if cell<v else .35,lw=.8))
        for block in range(length//e):
            ax.add_patch(Rectangle((block*e-.015,row-.33),e+.03,.66,
                fill=False,edgecolor=color,lw=1.35))
        ax.text(5.42,row,f'{v} mod {e} = {v%e}',va='center',fontsize=9,color=color)
    ax.set_xlim(-1.8,7.5)
    ax.set_ylim(len(rows)-.3,-.7)
    ax.set_xticks([]);ax.set_yticks([])
    for spine in ax.spines.values():spine.set_visible(False)
    ax.set_title('Prime valuations tiled in blocks of x, y, z',loc='left',fontsize=11,pad=14)


def same_flower_figure():
    image,roots=beta33_basins()
    fig,axes=plt.subplots(2,2,figsize=(12,9.6),dpi=170,
                         gridspec_kw={'height_ratios':[1.15,1]})
    fig.subplots_adjust(top=.83,bottom=.12,wspace=.23,hspace=.42,left=.07,right=.95)
    fig.suptitle('ONE FLOWER · TWO THIRD-EXPONENT LABELS',x=.07,y=.96,ha='left',fontsize=18,fontweight='bold')
    fig.text(.07,.91,'Fixed x = y = 3,  t = 1331/51984. The Newton map omits z; the arithmetic lift must retain it.',color=MUTED,fontsize=10)
    for ax,z in zip(axes[0],[2,5]):
        ax.imshow(image,extent=[-1.1,2.1,-1.4,1.4],origin='lower',interpolation='nearest')
        ax.scatter(roots.real,roots.imag,s=24,c=FG,edgecolor=BG,linewidth=.8)
        ax.set_xlabel('Re T');ax.set_ylabel('Im T')
        title='z = 2 · primitive lift exists' if z==2 else 'z = 5 · no primitive lift at this signature'
        ax.set_title(title,loc='left',fontsize=11,pad=10)
    valuation_tiles(axes[1,0],2)
    valuation_tiles(axes[1,1],5)
    fig.text(.07,.067,'11³ + 37³ = 228²  ·  gcd = 1',color=MINT,fontsize=11)
    fig.text(.53,.067,'2508³ + 8436³ = 228⁵  ·  gcd = 228',color=PINK,fontsize=11)
    fig.text(.07,.025,'Same numerical image array in both panels; equality of maps is algebraic. Tile lengths and remainders are exact.\n'
             'A missing primitive lift does not exclude nonprimitive representations. Finite basin pixels do not prove infinite orbit behavior.',
             color=MUTED,fontsize=8.5,linespacing=1.45)
    fig.savefig(ROOT/'same_flower_arithmetic.png')
    plt.close(fig)


def tripod_figure():
    fig,axes=plt.subplots(1,2,figsize=(12,6.7),dpi=170)
    fig.subplots_adjust(top=.76,bottom=.20,left=.075,right=.96,wspace=.22)
    fig.suptitle('THE THREE-RAY ARITHMETIC SKELETON',x=.075,y=.95,ha='left',fontsize=18,fontweight='bold')
    fig.text(.075,.895,'For t = a/c and 1 − t = b/c, a prime belongs to only one of a, b, c. Its valuation pair lies on one ray.',color=MUTED,fontsize=10)
    for ax,z in zip(axes,[2,5]):
        for xs,ys,color in [([0,10],[0,0],MINT),([0,0],[0,10],GOLD),([-10,0],[-10,0],BLUE)]:
            ax.plot(xs,ys,color=color,alpha=.55,lw=1.6)
        for r in range(3,11,3):
            ax.scatter([r,0],[0,r],s=48,facecolors='none',edgecolors=FG,alpha=.55,zorder=3)
        for r in range(z,11,z):
            ax.scatter([-r],[-r],s=48,facecolors='none',edgecolors=FG,alpha=.55,zorder=3)
        ax.scatter([3],[0],s=95,c=MINT,zorder=4)
        ax.scatter([0],[3],s=95,c=GOLD,zorder=4)
        ax.text(3.45,-.75,'p = 11',color=MINT,fontsize=9)
        ax.text(.7,3.1,'p = 37',color=GOLD,fontsize=9)
        color=BLUE if z==2 else PINK
        marker='o' if z==2 else 'X'
        ax.scatter([-4,-2],[-4,-2],s=100,c=color,marker=marker,zorder=5)
        ax.annotate('p = 2: (−4,−4)',xy=(-4,-4),xytext=(-9,-2.6),
                    color=color,fontsize=8.5,arrowprops={'arrowstyle':'-','color':color,'lw':.8})
        ax.annotate('p = 3, 19:\n(−2,−2)',xy=(-2,-2),xytext=(.7,-5.8),
                    color=color,fontsize=8.5,arrowprops={'arrowstyle':'-','color':color,'lw':.8})
        ax.scatter([0],[0],s=22,c=FG,zorder=6)
        ax.set_xlim(-10.7,10.7);ax.set_ylim(-10.7,10.7);ax.set_aspect('equal')
        ax.set_xticks([-10,-5,0,5,10]);ax.set_yticks([-10,-5,0,5,10])
        ax.grid(alpha=.09)
        ax.set_xlabel('vₚ(t)');ax.set_ylabel('vₚ(1 − t)')
        chi=Fraction(1,3)+Fraction(1,3)+Fraction(1,z)-1
        ax.set_title(f'(x,y,z) = (3,3,{z}) · χ = {chi}',loc='left',fontsize=12,pad=12)
    fig.text(.075,.065,'Open circles: allowed valuation spacings. Filled marks: actual prime valuations of the same rational parameter.\n'
             'Horizontal spacing x; vertical spacing y; negative diagonal spacing z. This is exact arithmetic data, not a Julia set.',
             color=MUTED,fontsize=9,linespacing=1.5)
    fig.savefig(ROOT/'valuation_tripod.png')
    plt.close(fig)


if __name__=='__main__':
    style()
    same_flower_figure()
    tripod_figure()
    print('Rendered same_flower_arithmetic.png and valuation_tripod.png')
