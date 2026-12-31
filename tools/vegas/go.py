from fin import *
C={'boulevard':dict(ex=1.25,fog=.4,fc=(.72,.6,.55),fd=420,bk=.9,cloud=.7,sat=.88,rest=.12,hi=1.35),'tunnel':dict(ex=1.7,fog=.3,fd=90),'strip':dict(ex=1.5,fog=.93,fc=(.62,.6,.68),fd=95,bk=.8,cloud=.5),'fremont':dict(ex=1.1,fog=.35,fc=(.7,.6,.62),fd=110,bk=.9,sat=.95,rest=.05,hi=1.5),'motel':dict(ex=1.4,fog=.45,fd=110,cloud=.6),'floor':dict(ex=.95,fog=.35,fc=(.8,.6,.5),fd=45,sat=.85,rest=.16,hi=1.35),'desert':dict(ex=1.5,fog=.45,fc=(.7,.6,.6),fd=2500,cloud=1.1,sat=.72)}
if __name__=='__main__':
    for n in sys.argv[1].split(','): three(n,**C[n])
