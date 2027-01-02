# daftar kunci tiap mode (detik). python3 jadwal.py <mode> [bagian n]
import sys,json,os
Q=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/waktu.json')); G=Q['kata']; L=.5; F=lambda a,b,d: [k/30 for k in range(int(a*30/d)*d,int(-(-b*30//d))*d+1,d)]
J=dict(dasar=F(Q['polos'],G[0]+L,4),hdri=F(G[0],G[1]+L,4),tekstur=F(G[1],G[2]+L,4),normal=F(G[2],G[3]+L,4),pantul=F(G[3],G[5]+L,4),air=F(0,Q['polos']+L,2)+F(G[5],24.2,3)+F(24.2,30,8),vol=F(G[4],G[5]+L,4)); J={k:sorted({round(x,3) for x in v}) for k,v in J.items()}
if __name__=='__main__':
    v=J[sys.argv[1]]; i,n=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>2 else (0,1); print(','.join('%.3f'%x for x in v[i::n]) if sys.argv[-1]!='jumlah' else len(v))
