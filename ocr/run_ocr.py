import sys, os, time, io
sys.path.insert(0,'/workspace')
import pymupdf, pytesseract
from PIL import Image

pdf = sys.argv[1]; out = sys.argv[2]
start = int(sys.argv[3]); end = int(sys.argv[4])  # inclusive-exclusive
done_marker = out + '.done_from'
resume = 0
if os.path.exists(done_marker):
    resume = int(open(done_marker).read().strip())

doc = pymupdf.open(pdf)
mode = 'a' if resume else 'w'
f = open(out, mode)
for i in range(max(start,resume), end):
    t0=time.time()
    pix = doc[i].get_pixmap(dpi=250)
    img = Image.open(io.BytesIO(pix.tobytes('png')))
    try:
        txt = pytesseract.image_to_string(img, config='--psm 3')
    except Exception as e:
        txt = f'[OCR ERROR {e}]'
    f.write(f'\n<<<PAGE {i+1}>>>\n')
    f.write(txt)
    f.flush()
    with open(done_marker,'w') as m: m.write(str(i+1))
    print(f'page {i+1} done in {time.time()-t0:.1f}s', flush=True)
f.close()
with open(done_marker,'w') as m: m.write(str(end))
print('ALL DONE', flush=True)
