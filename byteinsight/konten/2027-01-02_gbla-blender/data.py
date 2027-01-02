import pyarrow.fs as fs, pyarrow.dataset as ds, pyarrow.compute as pc, os,sys,time,pickle
from urllib.parse import urlparse
import requests,re
P=urlparse(os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy'))

po={'scheme':P.scheme or 'http','host':P.hostname,'port':P.port}
if P.username: po.update(username=P.username,password=P.password)
f=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=po,tls_ca_file_path=os.environ.get('SSL_CERT_FILE','/root/.ccr/ca-bundle.crt'))
R,th,ty,out=sys.argv[1:5]; r=float(sys.argv[5]); X,Y=107.7121,-6.9575
d=ds.dataset(f'overturemaps-us-west-2/release/{R}/theme={th}/type={ty}/',filesystem=f); b=(X-r,Y-r,X+r,Y+r); t=time.time()
F=(pc.field('bbox','xmin')<b[2])&(pc.field('bbox','xmax')>b[0])&(pc.field('bbox','ymin')<b[3])&(pc.field('bbox','ymax')>b[1])
T=d.to_table(filter=F); print(ty,T.num_rows,time.time()-t,T.column_names); pickle.dump(T.to_pylist(),open(out,'wb'))
