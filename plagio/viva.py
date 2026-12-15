#!/usr/bin/env python3
"""Deixa a foto mais viva antes da moldura: contraste em S, vibração (satura mais o que está apagado), brilho nas luzes e nitidez.
Uso: python3 plagio/viva.py FOTO SAIDA [forca=1.0]   (1.35 = bem viva, usado na foto da pista)"""
import sys, numpy as np
from PIL import Image, ImageFilter
src, dst, forca = sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(np.float32) / 255
# contraste em S suave
a = np.clip(a + .18 * forca * (a - .5) * (1 - np.abs(2 * a - 1)), 0, 1)
# vibração: satura mais o que está pouco saturado
mx, mn = a.max(2, keepdims=True), a.min(2, keepdims=True); sat = mx - mn
lum = (a * [.299, .587, .114]).sum(2, keepdims=True)
k = 1 + .55 * forca * (1 - sat) ** 1.5
a = np.clip(lum + (a - lum) * k, 0, 1)
# luzes quentes com brilho (bloom) e sombra levemente mais funda
img = Image.fromarray((a * 255).astype(np.uint8))
hi = np.clip((np.asarray(img).astype(np.float32) / 255 - .72) / .28, 0, 1)
bloom = np.asarray(Image.fromarray((hi * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))).astype(np.float32) / 255
a = np.clip(a + bloom * .35 * forca, 0, 1)
a = np.clip((a - .015) / .985, 0, 1)
img = Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))
img.save(dst, quality=95)
