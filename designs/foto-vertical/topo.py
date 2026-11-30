import cv2, numpy as np
rng = np.random.default_rng(3)
im = cv2.imread('original.jpg').astype(np.float32)
h, w = im.shape[:2]; H = 2000; top = H-h
R = 170
refl = np.repeat(im[:3].mean(0, keepdims=True), R, 0)
# espelho vai desfocando conforme sobe
band = np.zeros_like(refl)
row = im[:4].mean(0)
for i in range(R):                         # i=0 colado na foto
    s = 2 + 45*(i/R)**1.2
    band[R-1-i] = cv2.GaussianBlur(row[None], (0,0), s)[0]
canvas = np.zeros((H, w, 3), np.float32)
canvas[top:] = im
canvas[top-R:top] = band
# só parede: tira cano e mão das linhas de cima antes de preencher
lab = cv2.cvtColor(im.astype(np.uint8), cv2.COLOR_BGR2LAB).astype(np.int16)
nw = ~((lab[:,:,0] > 105) & (lab[:,:,2]-lab[:,:,1] > 2))
nw = cv2.dilate(nw.astype(np.uint8)*255, np.ones((41,41),np.uint8))
nw[400:] = 0
q = 4
wsm = cv2.resize(im, (w//q, h//q), interpolation=cv2.INTER_AREA).astype(np.uint8)
msm = cv2.resize(nw, (w//q, h//q), interpolation=cv2.INTER_NEAREST)
wall = cv2.resize(cv2.inpaint(wsm, msm, 30, cv2.INPAINT_TELEA), (w, h), interpolation=cv2.INTER_CUBIC).astype(np.float32)
src = canvas.copy(); src[top:] = wall
src[top-R:top] = 0
# parede: inpaint em baixa resolução + desfoque forte
sc = 8
small = cv2.resize(src, (w//sc, H//sc), interpolation=cv2.INTER_AREA).astype(np.uint8)
mask = np.zeros(small.shape[:2], np.uint8); mask[:top//sc+1] = 255
fill = cv2.inpaint(small, mask, 25, cv2.INPAINT_TELEA)
fill = cv2.GaussianBlur(fill.astype(np.float32), (0,0), 6)
fill = cv2.resize(fill, (w, H), interpolation=cv2.INTER_CUBIC)
fill = cv2.GaussianBlur(fill, (0,0), 25)
# mistura parede -> faixa espelhada
y = np.arange(H, dtype=np.float32)
t = np.clip((y-(top-R))/R, 0, 1); a = (t*t*(3-2*t))[:,None,None]      # 0 = parede, 1 = faixa/foto
mix = fill*(1-a) + canvas*a
mix[top:] = im                                            # foto original intacta
# leve escurecimento lá no alto (fundo calmo pro título)
g = np.clip(1-(y/top), 0, 1)[:,None,None]
mix[:top] *= (1-0.25*g[:top]**1.3)
# grão igual ao da foto na área gerada
n = cv2.GaussianBlur(rng.normal(0, 2.4, (top, w)).astype(np.float32), (0,0), 0.7)
mix[:top] += n[:,:,None]
cv2.imwrite('estendida-topo.png', np.clip(mix,0,255).astype(np.uint8))
