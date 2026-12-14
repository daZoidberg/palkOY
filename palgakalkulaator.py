import time

tulumaksuMäär = 0.22  #tulumaks 22%
töötusKindlustus = 0.016   #töötuskindlustuse makse fikseeritud 1.6%
brutoOK = False     #kontrolli jaoks on booleanid
pensionOK = False 
maksuvabaOK = False
print("TERE TULEMAST PALGAKALKULAATORISSE")
print("Alustuseks")
print("...")
time.sleep(1)
brutoPalgaInput = int(input("Sisesta enda brutopalk:"))       #kasutaja sisestab enda brutopalga ja see tehakse intiks
if  1000 <= brutoPalgaInput <= 5000:  #kontroll et number oleks vahemikus 1000 kuni 5000
    brutoOK = True     #kui on siis tehakse boolean Trueks
else:
    while brutoOK == False:  #seni kui ei ole sisestanud numbrit vahemikus 1000 ja 5000 ei ole boolean true
        print("Viga! Proovi uuesti!")
        brutoPalgaInput = int(input("Sisesta enda brutopalk:")) 
        if 1000 <= brutoPalgaInput <= 5000:
            brutoOK = True
 
pensioniMäär = input("Sisesta enda pensioni määr, kas 2, 4, 6:")   # user sisestab mis on ta pensioni sissemakse määr
if pensioniMäär == "2": # input jääb stringiks ja läbi if loopi tuleb pensioniMäär muutujale float väärtus
    pensioniMäär = 0.02
    pensionOK = True     #boolean muutub trueks, nii et j
if pensioniMäär == "4":
    pensioniMäär = 0.04
    pensionOK = True
if pensioniMäär == "6":
    pensioniMäär = 0.06
    pensionOK = True
else:
    while pensionOK == False:
        print("Viga!")
        pensioniMäärInput = input("Sisesta enda pensioni sissemakse määr, kas 2, 4, 6:")
        if pensioniMäärInput == "2":
            pensioniMäär = 0.02
            pensionOK = True
        if pensioniMäärInput == "4":
            pensioniMäär = 0.04
            pensionOK = True
        if pensioniMäärInput == "6":
            pensioniMäär = 0.06
            pensionOK = True

maksuvabaInput = int(input("Sisesta enda maksuvaba tulu määr kuu kohta:"))
if maksuvabaInput < 1000 and pensionOK == True: #kontrollib et maksuvaba tulu kuu kohta on väiksem kui 1000 eurot ja et eelmine pensioni määra samm on tehtud
    maksuvabaMäär = maksuvabaInput
    maksuvabaOK = True
if maksuvabaInput == 0:
    print("Oled sa kindel et ei kasuta maksuvaba tulu?")
    maksuvabaYN = input("Y/N")
    if maksuvabaYN == "y" or maksuvabaYN == "Y":
        maksuvabaMäär = maksuvabaInput
        maksuvabaOK = True
    if maksuvabaYN == "n" or maksuvabaYN == "N":
        while maksuvabaOK == False:
            print("Oled sa kindel et ei kasuta maksuvaba tulu?")
            maksuvabaYN = input("Y/N")
            if maksuvabaYN == "y" or maksuvabaYN == "Y":
                maksuvabaMäär = maksuvabaInput
                maksuvabaOK = True
else:
    while maksuvabaOK == False:
        print("Viga!")
        maksuvabaInput = int(input("Sisesta enda maksuvaba tulu määr kuu kohta:"))
        if maksuvabaInput == int and maksuvabaInput < 1000:
            maksuvabaMäär = maksuvabaInput
            maksuvabaOK = True

pensionSumma = pensioniMäär * brutoPalgaInput
töötusKSumma = töötusKindlustus * brutoPalgaInput
maksustatavPalk = (brutoPalgaInput - pensionSumma - töötusKSumma - maksuvabaMäär)
tulumaks = maksustatavPalk * tulumaksuMäär
netoPalkFinal = brutoPalgaInput - pensionSumma - töötusKSumma - tulumaks
netoPalkFinal = round(netoPalkFinal, 2)
print("Arvutan....")
time.sleep(2)
print("Sinu netopalk on", netoPalkFinal, "eurot")
time.sleep(1)

### karmo -- lisatud kas user soovib näha millised maksud ja kui palju tema brutopalgast maha läks, aasta palga kokkuvõte, failiks salvestamine. ->


mahaarvamisedKokku = pensionSumma + töötusKSumma + tulumaks                                                         # Liidab kokku kõik kuupalga mahaarvamised. 
naitaMakse = input("Kas soovid näha, mis maksud ja maksed brutopalgast maha lähevad? (jah/ei): ").strip().lower()   # Küsib kasutaja soovi, eemaldab vastuse otstest tühikud ja muudab tähed väikseks. 
if naitaMakse == "jah":                                                                                             # Näitab mahaarvamisi ainult siis, kui kasutaja vastab jah. 
    print(f"Tulumaks: {tulumaks:.2f} eurot")                                                                        # Näitab kuu tulumaksu kahe komakohaga. 
    print(f"Töötuskindlustusmakse: {töötusKSumma:.2f} eurot")                                                       # Näitab kuu töötuskindlustusmakset kahe komakohaga. 
    print(f"Kogumispensioni makse: {pensionSumma:.2f} eurot")                                                       # Näitab kuu pensionimakset kahe komakohaga. 
    print(f"Kokku mahaarvamisi: {mahaarvamisedKokku:.2f} eurot")                                                    # Näitab, kui palju brutopalgast kuus kokku maha läheb. 

aastaBruto = brutoPalgaInput * 12                                                                                   # Arvutab aastase brutopalga 12 ühesuguse kuupalga põhjal. 
aastaNeto = netoPalkFinal * 12                                                                                      # Arvutab aastase netopalga 12 ühesuguse kuupalga põhjal. 
aastaMaksud = mahaarvamisedKokku * 12                                                                               # Arvutab aasta maksude ja maksete kogusumma. 
print("Aastase palga kokkuvõte (kui palk ja maksumäärad on kõik 12 kuud samad):")                                   # Selgitab, mis tingimusel aastakokkuvõte kehtib. 
print(f"Aasta brutopalk: {aastaBruto:.2f} eurot")                                                                   # Näitab aasta brutopalka kahe komakohaga. 
print(f"Aasta netopalk: {aastaNeto:.2f} eurot")                                                                     # Näitab aasta netopalka kahe komakohaga. 
print(f"Aasta maksud ja maksed kokku: {aastaMaksud:.2f} eurot")                                                     # Näitab aasta mahaarvamiste kogusummat kahe komakohaga. 

salvesta = input("Kas soovid tulemused faili salvestada? (jah/ei): ").strip().lower()                               # Küsib salvestamise soovi ning korrastab vastuse tühikud ja suurtähed. 
if salvesta == "jah":                                                                                               # Salvestab tulemused ainult jah-vastuse korral. 
    try:                                                                                                            # Proovib faili avada ja tulemused sinna kirjutada. 
        with open("palgaarvutused.txt", "a", encoding="utf-8") as fail:                                             # Lisab tulemused faili lõppu, toetab täpitähti ja sulgeb faili pärast ise. 
            fail.write("PALGAARVUTUS\n")                                                                            # Kirjutab pealkirja; \n alustab failis uut rida. 
            fail.write(f"Kuu brutopalk: {brutoPalgaInput:.2f} eurot\n")                                             # Salvestab kuu brutopalga kahe komakohaga. 
            fail.write(f"Kuu netopalk: {netoPalkFinal:.2f} eurot\n")                                                # Salvestab kuu netopalga. 
            fail.write(f"Maksuvaba tulu kuus: {maksuvabaMäär:.2f} eurot\n")                                         # Salvestab arvutuses kasutatud kuu maksuvaba tulu. 
            fail.write(f"Tulumaks kuus: {tulumaks:.2f} eurot\n")                                                    # Salvestab kuu tulumaksu. 
            fail.write(f"Töötuskindlustusmakse kuus: {töötusKSumma:.2f} eurot\n")                                   # Salvestab kuu töötuskindlustusmakse. 
            fail.write(f"Kogumispensioni makse kuus: {pensionSumma:.2f} eurot\n")                                   # Salvestab kuu pensionimakse. 
            fail.write(f"Maksud ja maksed kuus kokku: {mahaarvamisedKokku:.2f} eurot\n")                            # Salvestab kuu mahaarvamiste kogusumma. 
            fail.write("Aastakokkuvõte eeldab sama palka ja maksumäärasid 12 kuud.\n")                              # Salvestab aastakokkuvõtte eelduse. 
            fail.write(f"Aasta brutopalk: {aastaBruto:.2f} eurot\n")                                                # Salvestab aasta brutopalga. 
            fail.write(f"Aasta netopalk: {aastaNeto:.2f} eurot\n")                                                  # Salvestab aasta netopalga. 
            fail.write(f"Aasta maksud ja maksed kokku: {aastaMaksud:.2f} eurot\n\n")                                # Salvestab aasta mahaarvamised ja jätab arvutuste vahele tühja rea. 
        print("Tulemused salvestati faili palgaarvutused.txt programmi käivitamise kaustas.")                       # Teatab, et salvestamine õnnestus ja kust faili leida. 
    except OSError:                                                                                                 # Püüab kinni faili avamisel või kirjutamisel tekkinud vea. 
        print("Faili salvestamine ebaõnnestus.")                                                                    # Teavitab veast, et programm ei katkeks veateatega. 


print("Täname kasutamast kalkulaatorit!")


