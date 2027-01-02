import OpenEXR,numpy as np
def exr(p):
    c={}
    for q in OpenEXR.File(p).parts:
        for k,v in q.channels.items(): c[k.split('.',1)[1]]=np.asarray(v.pixels,'f4')
    return dict(C=c['Combined'][...,:3],A=c['Combined'][...,3],M=c['Mist.Z'] if 'Mist.Z' in c else c.get('Mist.V',c.get('Mist.X')),Z=c['Depth.Z'])
