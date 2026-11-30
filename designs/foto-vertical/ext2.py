import cv2, numpy as np
rng = np.random.default_rng(1)
im = cv2.imread('original.jpg').astype(np.float32)
x0, x1 = 300, 1450
w = x1-x0; H = round(w*5/4); h = im.shape[0]; ext = H-h
pad = 400
src = cv2.copyMakeBorder(im, 0, 0, pad, pad, cv2.BORDER_REPLICATE)
base = src[h-24:h].mean(0)            # média das últimas linhas (sem grão)
base = cv2.GaussianBlur(base[None], (0,0), 1.2)[0]
slope = 0.32
rows = []
for d in range(1, ext+1):
    s = d*slope
    M = np.float32([[1,0,s],[0,1,0]])
    r = cv2.warpAffine(base[None], M, (base.shape[0],1), borderMode=cv2.BORDER_REPLICATE)[0]
    # fica um pouco mais escuro e suave lá embaixo (profundidade)
    k = d/ext
    r = cv2.GaussianBlur(r[None], (0,0), 0.5+3*k)[0] * (1-0.10*k)
    rows.append(r)
ext_img = np.stack(rows)[:, pad+x0:pad+x1]
top = im[:, x0:x1]
out = np.vstack([top, ext_img])
# emenda suave: mistura as 12 últimas linhas da foto com a extensão
for i in range(12):
    a = (i+1)/13
    y = h-12+i
    out[y] = top[y]*(1-a*0.5) + ext_img[0]*(a*0.5)
# grão parecido com o da foto
g = rng.normal(0, 2.2, (ext, w, 1)).astype(np.float32)
out[h:] += cv2.GaussianBlur(g, (0,0), 0.6)[:, :, None] if g.ndim==2 else cv2.GaussianBlur(g[:,:,0], (0,0), 0.6)[:,:,None]
cv2.imwrite('estendida.png', np.clip(out,0,255).astype(np.uint8))
print(w, H, ext)
