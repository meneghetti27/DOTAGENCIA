import cv2, numpy as np
im = cv2.imread('estendida.png')
# HD: amplia para 2160x2700 (4:5)
up = cv2.resize(im, (2160, 2700), interpolation=cv2.INTER_LANCZOS4)
# limpa o ruído de JPEG antes de dar nitidez
up = cv2.bilateralFilter(up, 5, 10, 5)
lab = cv2.cvtColor(up, cv2.COLOR_BGR2LAB).astype(np.float32)
L = lab[:,:,0]
# contraste local (clareza) + curva em S suave
clahe = cv2.createCLAHE(clipLimit=1.2, tileGridSize=(8,8))
Lc = clahe.apply(L.astype(np.uint8)).astype(np.float32)
L = 0.8*L + 0.2*Lc
x = L/255; L = 255*(x + 0.10*np.sin(2*np.pi*(x-0.5))*(-1)*(-1)*0.5*np.sign(1))  # leve S
L = np.clip(255*((L/255-0.5)*1.06+0.5), 0, 255)
lab[:,:,0] = L
# vibração: mais cor onde a cor é fraca, sem estourar o vermelho
a = lab[:,:,1]-128; b = lab[:,:,2]-128
chroma = np.sqrt(a*a+b*b)
boost = 1.0 + 0.22*np.clip(1-chroma/50, 0, 1) + 0.10
lab[:,:,1] = np.clip(128+a*boost, 0, 255); lab[:,:,2] = np.clip(128+b*boost, 0, 255)
out = cv2.cvtColor(lab.astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32)
# nitidez (unsharp em duas escalas)
for s, amt in ((1.0, 0.7), (3, 0.15)):
    bl = cv2.GaussianBlur(out, (0,0), s); out = out + amt*(out-bl)
# vinheta leve
yy, xx = np.mgrid[0:2700, 0:2160].astype(np.float32)
r = np.sqrt(((xx-1080)/1080)**2 + ((yy-1350)/1350)**2)
out *= (1 - 0.18*np.clip(r-0.6, 0, 1)**1.5)[:,:,None]
out = np.clip(out, 0, 255).astype(np.uint8)
cv2.imwrite('foto-vertical-hd.jpg', out, [cv2.IMWRITE_JPEG_QUALITY, 95])
cv2.imwrite('foto-vertical-1080x1350.jpg', cv2.resize(out, (1080,1350), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 95])
