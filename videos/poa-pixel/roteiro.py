"""Linha do tempo: falas, início de cada uma e tempo de cada palavra (vindo do ElevenLabs)."""
VEL=1.12
W={
'p2':"Ah,|.8|1.16 ia|1.28|1.36 informar|1.56|1.84 vocês...|1.88|2.7 mas|2.96|3.12 iam|3.2|3.36 falar|3.4|3.6 que|3.64|3.68 eu|3.72|3.76 tô|3.84|4 louco.|4.04|4.72",
'n1':"Essa|.08|.32 frase|.4|.72 foi|.8|.96 dita|1.04|1.2 por|1.24|1.28 um|1.36|1.44 piloto|1.49|1.76 de|1.8|1.84 avião|1.96|2.6 chegando|2.64|2.96 em|3.04|3.12 Porto|3.2|3.32 Alegre.|3.36|4.2 Sábado|4.48|4.72 à|4.8|4.84 noite,|4.88|5.5 novembro|5.68|6 de|6.08|6.24 2022.|6.28|7.6",
'p1':"Por|.15|.2 gentileza,|.28|1 só|1.2|1.36 por|1.44|1.6 curiosidade...|1.68|2.64 tem|2.88|2.96 algum|3.04|3.28 reporte|3.56|3.88 de|3.92|4 algum|4.08|4.24 objeto,|4.44|5.12 praticamente|5.28|5.92 sobre|6|6.16 Porto|6.32|6.56 Alegre,|6.64|7.24 um|7.36|7.44 pouquinho|7.48|7.76 ao|7.84|7.92 sul?|8|8.4",
'c1':"Negativo.|.37|1.1",
'n2':"Só|.08|.2 que|.24|.32 ela|.4|.48 resolve|.68|.88 perguntar|.96|1.44 pra|1.56|1.68 mais|1.76|2 um|2.04|2.08 avião.|2.24|2.8 E|2.88|2.92 o|2.96|3.04 cara|3.08|3.2 responde...|3.28|4",
'p3':"Na|.08|.16 verdade,|.24|1 a|1.2|1.28 gente|1.36|1.52 tá|1.6|1.68 vendo|1.72|1.84 essas|1.92|2.16 luzes|2.24|2.64 desde|2.76|3.04 lá|3.08|3.12 de|3.2|3.28 Confins.|3.36|4.2 São|4.56|4.8 três|4.88|5.12 luzes,|5.2|5.84 girando|5.88|6.16 em|6.2|6.24 espiral|6.32|6.8 entre|6.92|7.04 elas.|7.12|7.8 Bem|7.92|8.08 forte.|8.24|8.7",
'n3':"Confins|.29|.56 fica|.64|.8 em|.88|.96 Minas|1.04|1.2 Gerais.|1.28|2.1 Ele|2.24|2.32 tava|2.4|2.56 vendo|2.6|2.8 aquilo|2.92|3.12 há|3.17|3.28 mais|3.32|3.52 de|3.64|3.76 mil|3.88|4 quilômetros.|4.12|5.1",
'n4':"A|.08|.16 Força|.24|.48 Aérea|.56|.88 olhou|.96|1.12 os|1.2|1.28 radares.|1.32|2.1 Nada.|2.4|3.08 Três|3.36|3.6 noites|3.68|3.92 depois...|4|4.8 pilotos|4.93|5.28 de|5.4|5.52 quatro|5.56|5.84 aviões|5.96|6.32 viram|6.4|6.56 luzes|6.64|6.96 de|7.04|7.12 novo.|7.2|7.76",
'n5':"Pra|.08|.16 astrônomos,|.32|1.12 o|1.2|1.28 mais|1.32|1.52 provável|1.6|2.16 é|2.2|2.24 que|2.32|2.4 era|2.44|2.48 o|2.56|2.64 sol,|2.72|3.2 batendo|3.32|3.6 em|3.64|3.68 satélites.|3.76|4.8 Mas|4.96|5.04 lá|5.08|5.12 em|5.2|5.36 cima,|5.44|6 no|6.04|6.08 escuro...|6.16|7.1 ninguém|7.2|7.6 sabia|7.68|8 disso.|8.12|8.6 E|8.76|8.8 tu?|8.88|9.36 Avisava|9.4|9.76 a|9.84|9.92 torre...|10.04|10.56 ou|10.68|10.8 ficava|10.88|11.2 quieto?|11.36|11.84",
}
DUR=dict(p2=4.76,n1=7.65,p1=8.45,c1=1.2,n2=4.05,p3=8.75,n3=5.15,n4=7.8,n5=11.9)
# (id, corte inicial, pausa antes)
ORD=[('p2',2.90,.25),('n1',0,.35),('p1',0,.55),('c1',0.3,.35),('n2',0,.45),('p2',.35,.3),('p3',0,.25),('n3',0,.35),('n4',0,.35),('n5',0,.4)]
QUEM=dict(p1='AVIÃO 1',p2='AVIÃO 2',p3='AVIÃO 2',c1='TORRE')
CLIPES=[];t=0
for k,c,g in ORD:
    t+=g; d=(DUR[k]-c)/VEL
    ws=[(a,t+(float(b)-c)/VEL,t+(float(e)-c)/VEL) for a,b,e in (x.split('|') for x in W[k].split(' ')) if float(b)>=c-.01]
    CLIPES.append(dict(id=k,corte=c,ini=t,fim=t+d,palavras=ws)); t+=d
TOTAL=t+1.6
if __name__=='__main__':
    for c in CLIPES: print(c['id'],round(c['ini'],2),round(c['fim'],2))
    print(TOTAL)
