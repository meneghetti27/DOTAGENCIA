"""Narração dos reels do Rosa: mesmo motor de ../poa-pixel/narrar.py, com a marca, as vozes e o logo daqui.
Uso: python3 narrar.py REEL folha q saida.png | video saida.mp4 | capa saida.jpg"""
import sys,os; A_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(A_,'../poa-pixel')); sys.path.insert(0,A_)
import importlib.util as u
e=u.spec_from_file_location('motor',A_+'/../poa-pixel/narrar.py'); n=u.module_from_spec(e); sys.modules['motor']=n; e.loader.exec_module(n)
# o dono pediu pra variar o logo do final entre os 8
LOGOS=dict(rebaixado=1,nomerosa=1,baleias=2,gratis=2,multa=3,caixas=3,entrada=4,casa23=4,hippies=5,gelo=5,imperador=6,peixao=6,fogosrosa=7,semluz=7,chuva=8,tesouro=8,festas=1,agenda=4,voltafesta=7,tranquila=8,emergencia=5,previsao=8,esfria=5,mala=2,silencio=7,sairdecasa=1,dia1=4,ressaca=6,marum=3,horavolta=2,diavolta=5,voltapoa=1,bebeu=3,antesdesair=4,semingresso=7,nortesul=6,planob=8,pane=3,criancapet=4,busao=1,golpe=6,morrofala=1,siri=2,chineloperdido=3,hippie75=4,rosa2050=5,vintequatro=6,rosanews=7,tribunal=8,garopabaouimbituba=1,rosabbb=2,satelite=3,vermelha=4,trilhaluz=5,pordosol=6,piscinanatural=7,rosachuva=8,poucagrana=1,diaperfeito=2,batuta=3,tiposrosa=4,morarnorosa=5,gauchonorosa=6,promessas=7)
n.AQV=os.environ.get('VOZES',A_+'/vozes/'); n.MARCA='ROSA EM PIXELS'; n.LOGO=A_+f'/logos/perfil-{LOGOS.get(sys.argv[1] if len(sys.argv)>1 else "",2)}.png'; n.FECHO='*Segue a gente, pra ver mais *Praia do *Rosa em *pixels!'
from rosa import TU,MI,JO; n.GAU=lambda t,b=1,o=2:(TU(t,b,o,1),MI(t,b,o),JO(t,b,o))
if __name__=='__main__': n.principal()
