"""Render parameter paths, transported roots and the branches of the genus-two cover."""
from pathlib import Path
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import numpy as np

ROOT=Path(__file__).resolve().parent
INK="#1b2939"; GREY="#617488"; GRID="#e0e7ef"
PALETTE=["#137d82","#bb4d30","#6b59aa","#2869a3","#9f6900"]


def read(name):
    return json.loads((ROOT/name).read_text())


def style(ax):
    ax.set_aspect("equal",adjustable="box")
    ax.grid(True,color=GRID,linewidth=.65,zorder=0)
    ax.axhline(0,color=GREY,lw=.65,zorder=0)
    ax.axvline(0,color=GREY,lw=.65,zorder=0)
    ax.spines[["top","right"]].set_visible(False)
    ax.tick_params(labelsize=8,colors=GREY)
    ax.xaxis.set_major_locator(MaxNLocator(5))
    ax.yaxis.set_major_locator(MaxNLocator(5))


def transport():
    loops=read("eigen_dynamics_results.json")["root_monodromy"]
    fig,axes=plt.subplots(2,3,figsize=(11.5,6.8))
    fig.subplots_adjust(left=.075,right=.98,bottom=.135,top=.83,hspace=.52,wspace=.26)
    fig.text(.075,.95,"Five roots under continuation",fontsize=21,weight="bold",color=INK)
    fig.text(.075,.90,"A parameter returns to its starting point. A labelled root can finish on another sheet.",color=GREY)
    for col,(loop,title,branch) in enumerate(zip(loops,["Loop around 0","Loop around 1","Loop around both"],[[0],[1],[0,1]])):
        ax=axes[0,col];style(ax);path=np.asarray(loop['parameter_path']);ax.plot(*path.T,color=INK,lw=1.8)
        ax.scatter(branch,np.zeros(len(branch)),marker="x",s=47,c="#ae4132",zorder=3)
        ax.scatter(*path[0],s=26,c=INK,zorder=3)
        ax.annotate("",xy=path[20],xytext=path[15],arrowprops=dict(arrowstyle="->",color=INK,lw=1.6))
        radius=loop["radius"]*1.16; center=loop["center"]
        ax.set(xlim=(center-radius, center+radius),ylim=(-radius,radius))
        ax.set_title(title,fontsize=12,fontweight="bold",color=INK)
        ax.set_xlabel("Re t",fontsize=8); ax.set_ylabel("Im t",fontsize=8)
        ax=axes[1,col];style(ax);pts=np.asarray(loop['eigenvalue_paths_by_sample'])
        for k,color in enumerate(PALETTE):
            q=pts[:,k,:]
            ax.plot(*q.T,color=color,linewidth=1.8)
            ax.scatter(*q[0],s=20,color=color,edgecolor="white",linewidth=.45,zorder=3)
        ax.set_title("Cycle type  "+" + ".join(str(v) for v in sorted(loop["cycle_lengths"],reverse=True)),fontsize=11,color=INK)
        ax.set_xlabel("Re T",fontsize=8); ax.set_ylabel("Im T",fontsize=8)
    fig.text(.075,.035,"Top: complex parameter t (crosses mark branch values).  Bottom: complex root T of β(T) = t, one colour per starting label.\n"
             "Paths are numerical. The cycle types follow exactly from the local degrees 3, 3 and 5.",fontsize=9,color=GREY)
    fig.savefig(ROOT/"root_transport.png",dpi=160,facecolor="white")
    plt.close(fig)


def obstruction():
    fig,axes=plt.subplots(1,2,figsize=(10,5))
    fig.subplots_adjust(left=.08,right=.98,bottom=.18,top=.80,wspace=.32)
    fig.text(.08,.93,"Two projections of the flower",fontsize=20,weight="bold",color=INK)
    for ax in axes:style(ax)
    a=axes[0];branch=read('hyperelliptic_flower_results.json')['branch_coordinates_numerical'];theta=np.linspace(0,2*np.pi,256)
    for ring,col in [('outer',PALETTE[0]),('inner',PALETTE[1])]:
        rows=[r for r in branch if r['ring']==ring];pts=np.array([r['point'] for r in rows]);radius=rows[0]['radius']
        a.plot(radius*np.cos(theta),radius*np.sin(theta),ls=':',lw=1.2,color=col)
        a.plot(*np.vstack([pts,pts[0]]).T,color=col,alpha=.6,lw=1.1)
        a.scatter(*pts.T,s=44,color=col,marker='D',label=f'{ring} radius {radius:.3f}',zorder=3)
    a.set_title("Six hyperelliptic branch points",fontsize=12,weight='bold');a.set_xlabel("Re V");a.set_ylabel("Im V")
    a.legend(loc='upper right',fontsize=7,framealpha=.94);a.margins(.13)
    a=axes[1];case=read('transport_results.json')['newton_controls'][1]
    assert case['signature']==[3,3,5] and case['t_parameter']=='1/2'
    for i,cert in enumerate(case['finite_marked_preimage_certificates']):
        coeff=cert['homogeneous_preimage_polynomial']['coefficients_descending'];pre=np.roots([float(v) for v in coeff])
        roots=np.roots([float(v) for v in cert['target_root_polynomial']['coefficients_descending']])
        col=PALETTE[i];a.scatter(pre.real,pre.imag,marker='o',facecolors='none',edgecolors=col,s=33,linewidths=1.15,label=f"10 preimages of {cert['target_marked_roots']}")
        a.scatter(roots.real,roots.imag,s=48,marker='D',color=col,zorder=4,label=f'2 targets in {cert["target_marked_roots"]}')
    a.set_title("Twenty failures of the weight test",fontsize=12,weight='bold');a.set_xlabel("Re T");a.set_ylabel("Im T")
    a.margins(.15);a.legend(loc='best',fontsize=7,framealpha=.94)
    fig.text(.08,.045,"Diamonds at left lie on two reciprocal radii. At right, each open circle has Newton local degree 1 and maps to a point of weight 3.\n"
             "Locations are numerical for display. The sextic and the two degree-ten preimage certificates give exact counts.",fontsize=8,color=GREY)
    fig.savefig(ROOT/'transport_obstruction.png',dpi=160,facecolor='white');plt.close(fig)


if __name__=="__main__":
    transport()
    obstruction()
