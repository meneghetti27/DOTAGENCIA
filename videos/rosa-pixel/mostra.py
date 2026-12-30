from rosa import *
t=.7; c=[]
for k,f in enumerate((baia,lambda t:baia(t,1),tarde,cinza,morro,br,sala,lambda t:mar(t))):
    im=f(t)
    [lambda:0,lambda:cola(im,fusca(),135,330,1,0,'b'),lambda:cola(im,baleia(t),135,280),lambda:(chuva(im,t),fig(im,capa(t),135,376,t)),lambda:cola(im,fusca(),120,ry(120)+14,1,23,'b'),lambda:cola(im,guincho(t,RO1),135,330,1,0,'b'),lambda:(cola(im,geladeira(),200,332,1,0,'b'),cola(im,rede(TU(t,0,0)),90,250),cola(im,banheira(MI(t)),90,420),chuveiro(im,150,170,t),cola(im,papel(),230,400)),lambda:(cola(im,peixe(t),100,240),cola(im,barco(),180,330),cola(im,saco(t),50,400),cola(im,caixa(t,preso=1),130,420),cola(im,martelo(t),220,420))][k]()
    c.append(im)
im=tarde(t); cola(im,cavalo(t,imperador(t)),100,340,1,0,'b'); fig(im,DOR(t),60,376,t); fig(im,HIP(t,0),140,376,t); fig(im,HIP(t,1),220,376,t); c.append(im); im=raios(RO1,RO2,t); cola(im,prancha(),60,240); cola(im,balsa(t),180,240); fig(im,SOG(t),135,376,t); c.append(im)
g=Image.new('RGB',(L*5,A*2)); [g.paste(x.convert('RGB'),(i%5*L,i//5*A)) for i,x in enumerate(c)]; g.save(sys.argv[1])
