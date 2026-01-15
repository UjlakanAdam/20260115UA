def beolvas():
    f=open("be1.txt", "r", encoding="utf-8")
    elsosor=f.readline().strip().split(" ")
    k=int(elsosor[1])
    lista=f.readlines()
    f.close()
    szekvencia_lista=[]
    i=0
    while i<len(lista):
        sor=lista[i].strip()
        szekvencia_lista.append(sor[0:3])
        i+=1
    return k, szekvencia_lista
beolvas()

def szotar_eloallitas(k, szl):
    szotar={}
    for i in range(0,len(szl),1):
        vizsgalt=szl[i]
        if len(vizsgalt)==k:
            if vizsgalt in szotar:
                szotar[vizsgalt]+=1
            else:
                szotar[vizsgalt]=1
    return szotar

def maxkereses(szotar):
    max_ertek=0
    max_hely=""
    for kulcs in szotar:
        if szotar[kulcs]>max_ertek:
            max_ertek=szotar[kulcs]
            max_hely=kulcs
            
    return max_ertek, max_hely

def kiir(max_ertek, max_hely):
    f=open("kiir.txt", "w", encoding="utf-8")
    f.write(f"{max_ertek}\n{max_hely}")
    f.close()