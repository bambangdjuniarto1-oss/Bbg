import cv2; from dunia import *; from cerita import *
d=Dunia(); u=par(CUT['longsor']+4.6); u['ins']=[i for i in u['ins'] if not (i[0][0]<-.4 and i[0][1]>1.9)]; u.update(CP=(.25,2.6,6.6),CT=(0,1.3,-.5)); cv2.imwrite('../../bahan/dua-menit/cover.jpg',d.gambar(u)[...,::-1],[1,96])
