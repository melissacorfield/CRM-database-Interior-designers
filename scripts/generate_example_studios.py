import json, random, datetime as dt, os, sys
random.seed(7)
OUT = sys.argv[1]
T = dt.date(2026,11,26)
def d(n): return (T - dt.timedelta(days=n)).isoformat()
def f(n): return (T + dt.timedelta(days=n)).isoformat()

MAIN = ["House & Garden Top 100","AD100","ELLE Decoration designers to know","ELLE Decoration Designer of the Year","Country Life Top 100","Country & Town House 50 Finest","Country & Town House Titans of Design","Spear's best interior designers","Andrew Martin Review","Homes & Gardens Designer of the Year"]
EMERGING = ["ELLE Decoration young talent","Homes & Gardens Next in Design"]
PATTERNS = ["Arden Weave","Thornbury Linen","Esher Damask","Coombe Velvet","Halden Stripe","Marlow Check","Wren Toile","Kestrel Bouclé"]
COLS = ["Oyster","Moss","Indigo","Ochre","Stone","Claret","Sage","Ink","Flax","Smoke"]
BOOKS = ["Arden collection","Riverside linens","Heritage velvets","Toile and stripe"]
RIVALS = ["Hartwell & Lowe","Maison Ferrand","Ashdown Textiles","Corvin Weaving","Delaunay Soieries","Pemberton Mills"]
WORKROOMS = ["Fenwick Curtain Workroom","Bramley & Daughters Upholstery","Kensal Soft Furnishings","The Battersea Workroom","Hollis Upholstery","Marchmont Drapery"]
FIRST = ["Harriet","Oliver","Sophia","Edward","Imogen","Rafe","Clementine","Hugo","Lucinda","Felix","Arabella","Jonah","Tamsin","Ptolemy","Saskia","Luca","Beatrix","Jasper","Ottilie","Kit","Freya","Ned","Isla","Rupert","Delphine","Max","Ines","Theo","Marnie","Caspar","Allegra","Seb","Nell","Otto","Romilly","Bay","Elodie","Fenn","Juno","Wilf"]
LAST = ["Ashcombe","Vane","Pelham","Strand","Ludlow","Ferrars","Holloway","Quill","Marchetti","Osei","Abernethy","Lowther","Brandt","Carver","Ito","Delacroix","Penrose","Whitby","Okafor","Sinclair","Hale","Morland","Rivers","Achterberg","Vasquez","Kerr","Dunmore","Ravel","Ashworth","Fane"]
AREAS = ["Chelsea","Pimlico","Notting Hill","Belgravia","Marylebone","Fulham","Battersea","Clerkenwell","Kensington","Hampstead","Islington","Mayfair","Shoreditch","Wandsworth","Barnes"]
STYLES = ["Layered English country house","Pared-back contemporary, natural materials","Maximalist colour and pattern","Classical with a modern edge","Quiet luxury, tonal and textural","Eclectic, collected, antiques-led","Georgian restoration","Mid-century inflected, warm modern"]
names = ["Ashcombe Vane Interiors","Studio Pelham","Ludlow & Strand","Ferrars House","Quill Interiors","Marchetti Lowther","Holloway Design Studio","Osei Penrose","Abernethy & Co","Brandt Carver Studio","Studio Ito","Delacroix Whitby","Okafor Sinclair Interiors","Hale & Morland","Rivers Design","Achterberg Vasquez","Kerr Dunmore Studio","Studio Ravel","Ashworth Fane","Lowther Grey Interiors","Penhallow Studio","Marlowe & Ash","Studio Wilde","Thistle & Rowan","Fenimore Lane Interiors"]

# (main lists count, emerging, engagement 0-6, projectType, businessType)
plan = [
 (5,0,6,"Private homes and boutique hotels","Limited company"),
 (4,0,5,"Private homes","LLP"),
 (3,0,2,"Private homes","Limited company"),
 (3,0,4,"Boutique hotels","Limited company"),
 (4,0,1,"Private homes","Limited company"),
 (2,0,6,"Private homes","Limited company"),
 (2,0,3,"Private homes","Partnership"),
 (2,0,4,"Private homes and boutique hotels","Limited company"),
 (2,0,0,"Private homes","Limited company"),
 (2,0,2,"Private homes","LLP"),
 (2,0,5,"Private homes","Limited company"),
 (2,0,1,"Private homes","Sole trader"),
 (1,0,0,"Private homes","Limited company"),
 (1,0,3,"Private homes","Limited company"),
 (1,0,1,"Private homes","Sole trader"),
 (1,0,0,"Boutique hotels","Limited company"),
 (1,0,2,"Private homes","Limited company"),
 (1,0,0,"Private homes","Limited company"),
 (1,1,4,"Private homes","Limited company"),
 (1,0,1,"Private homes and boutique hotels","Limited company"),
 (0,1,3,"Private homes","Sole trader"),
 (0,1,2,"Private homes","Limited company"),
 (0,1,0,"Private homes","Sole trader"),
 (0,1,1,"Private homes","Limited company"),
 (1,0,6,"Private homes","Limited company"),
]
STAGES = ["enquiry","sample","specified","quote","reserve","cfa","ordered","delivered","lost"]
PROB = {"enquiry":.05,"sample":.1,"specified":.3,"quote":.5,"reserve":.6,"cfa":.8,"ordered":1,"delivered":1,"lost":0}
uid = [0]
def nid(p): uid[0]+=1; return f"{p}{uid[0]}"
used = set()
def person():
    while True:
        n = random.choice(FIRST)+" "+random.choice(LAST)
        if n not in used: used.add(n); return n

docs = {}
for i,(nm,(mains,em,eng,ptype,btype)) in enumerate(zip(names,plan)):
    principal = person(); senior = person(); junior = person(); mgr = person()
    slug = nm.lower().replace("&","and").replace(" ","-")
    people = [
      {"name":principal,"role":"Principal"},
      {"name":senior,"role":"Senior designer"},
      {"name":junior,"role":"Junior designer"},
      {"name":mgr,"role":"Studio manager"},
    ]
    if eng>=5: people.append({"name":person(),"role":"Accounts"})
    for p in people:
        first,last = p["name"].split()
        p["email"] = f"{first.lower()}@{slug.replace('-','')[:18]}.example"
    lists = [{"list":l,"year":random.choice([2026,2026,2025])} for l in random.sample(MAIN,mains)]
    if em: lists.append({"list":random.choice(EMERGING),"year":2026 if mains==0 else 2024})
    # one stale appearance to show the editions rule
    if i==4: lists.append({"list":"Spear's best interior designers" if "Spear's best interior designers" not in [x["list"] for x in lists] else "AD100","year":2022})
    tl=[]; samples=[]; opps=[]; orders=[]
    def ev(days,typ,who,note): tl.append({"id":nid("t"),"date":d(days),"type":typ,"person":who,"note":note})
    base = {0:None,1:random.choice([20,75,110]),2:random.choice([12,40]),3:random.choice([8,30]),4:6,5:4,6:3}[eng]
    if i==2: base=70   # Tier 1 not contacted in 60 days
    if i==11: base=120 # gone quiet
    if eng>=1:
        ev(base+60 if eng>1 else base,"Email",principal,"Introduction and invitation to the September showcase")
        ev(base+50 if eng>1 else base-3,"Invitation",principal,"Invited to the Chelsea Harbour showcase, September")
    if eng>=2:
        ev(base+45,"Event attended",principal,"Came to the September showcase with "+senior.split()[0])
        ev(base+30,"Meeting",senior,"Breakfast at the studio. Interested in natural linens for a country project")
    if eng>=3:
        p=random.choice(PATTERNS); c=random.choice(COLS)
        sent = base+15
        samples.append({"id":nid("s"),"type":"Cutting","pattern":p,"colourway":c,"sentOn":d(sent),"requestedBy":junior,"returnBy":"","followedUp":True,"returned":False})
        mp=random.choice(PATTERNS); mc=random.choice(COLS)
        msent = 16 if i in (6,13) else base+10
        samples.append({"id":nid("s"),"type":"Memo sample","pattern":mp,"colourway":mc,"sentOn":d(msent),"requestedBy":junior,"returnBy":d(msent-28),"followedUp": i not in (6,13),"returned":False})
        ev(sent,"Sample sent",junior,f"Cutting of {p} in {c}")
        ev(msent,"Sample sent",junior,f"Memo sample of {mp} in {mc}")
        if i in (6,13): pass
        samples.append({"id":nid("s"),"type":"Pattern book","pattern":random.choice(BOOKS),"colourway":"","sentOn":d(base+40),"requestedBy":mgr,"returnBy":"","followedUp":True,"returned":False})
    projects=[]
    if eng>=4:
        proj = random.choice(["Cotswold farmhouse","Holland Park townhouse","Mayfair apartment","Norfolk rectory","Hotel on the Strand","Chelsea mews house","Sussex manor"])
        projects.append({"name":proj,"type":"Boutique hotel" if "Hotel" in proj else "Private home","status":"In progress","fireCert": "Hotel" in proj})
        st = {4:"specified",5:random.choice(["reserve","cfa","quote"]),6:"delivered"}[eng]
        if i==1: st="reserve"
        p=random.choice(PATTERNS); c=random.choice(COLS); m=random.choice([18,24,32,45,60]); v=m*random.choice([96,118,135,152])
        o={"id":nid("o"),"pattern":p,"colourway":c,"project":proj,"workroom":random.choice(WORKROOMS),"stage":st,"metres":m,"value":v,"nextAction":"","nextDate":"","reserveExpiry":"","lostReason":"","updatedOn":d(base+2)}
        if st=="reserve": o["reserveExpiry"]=f(4) if i==1 else f(19); o["nextAction"]="Confirm order before reserve expires"; o["nextDate"]=f(2)
        elif st=="cfa": o["nextAction"]="Chase CFA sign-off"; o["nextDate"]=d(1)
        elif st=="quote": o["nextAction"]="Follow up pro forma"; o["nextDate"]=f(0)
        elif st=="specified": o["nextAction"]="Send quote for "+proj; o["nextDate"]=f(3)
        if i==7: o["updatedOn"]=d(41); o["nextDate"]=d(12)  # idle opportunity
        opps.append(o)
        ev(base+5,"Specification",senior,f"{p} in {c} specified for {proj}, {m} m")
        if eng>=6:
            orders.append({"id":nid("r"),"date":d(base+1),"ref":"SO-"+str(41000+i*7),"metres":m,"value":v,"placedBy":o["workroom"],"project":proj,"attributed":True})
            p2=random.choice(PATTERNS); m2=random.choice([12,20,28]); v2=m2*128
            orders.append({"id":nid("r"),"date":d(150+i),"ref":"SO-"+str(39000+i*5),"metres":m2,"value":v2,"placedBy":"Studio","project":"Earlier project","attributed":False})
            ev(base+1,"Order",o["workroom"],f"Order placed by workroom: {m} m of {p}, attributed to the studio")
            opps.append({"id":nid("o"),"pattern":random.choice(PATTERNS),"colourway":random.choice(COLS),"project":"Second phase, "+proj,"workroom":o["workroom"],"stage":"enquiry","metres":15,"value":1800,"nextAction":"Send stock and lead time","nextDate":f(1),"reserveExpiry":"","lostReason":"","updatedOn":d(5)})
        if i==10:
            opps.append({"id":nid("o"),"pattern":"Esher Damask","colourway":"Claret","project":"Belgravia flat","workroom":"","stage":"lost","metres":22,"value":2900,"nextAction":"","nextDate":"","reserveExpiry":"","lostReason":"Lead time","updatedOn":d(60)})
    acct={"status":"None","sentOn":"","receivedOn":"","approvedOn":"","discount":"","terms":"","contact":""}
    if eng>=4: acct.update(status="Application sent",sentOn=d(base+8))
    if eng>=5: acct.update(status="Approved",sentOn=d(base+20),receivedOn=d(base+14),approvedOn=d(base+10),discount=random.choice([25,30,35]),terms="30 days",contact=people[-1]["name"])
    if eng>=6: acct.update(approvedOn=d(200))
    consent = {"status":"Not asked","date":""}
    if eng>=2: consent={"status":"Opted in","date":d(base+44)}
    if i==9: consent={"status":"Opted out","date":d(30)}
    sig=[
     {"date":d(random.randint(2,20)),"type":"Instagram","text":random.choice(["Posted the finished drawing room of a Kensington house","Reel of a stone and linen bathroom in Somerset","Behind the scenes at a hotel installation","Mood board in ochre and moss for a new country project"]),"source":"Instagram"},
     {"date":d(random.randint(5,60)),"type":random.choice(["Project","Press"]),"text":random.choice(["Featured in House & Garden: a Georgian rectory in Norfolk","New hotel project announced in Fitzrovia","Shortlisted for a design award","Country Life feature on a Wiltshire manor"]),"source":random.choice(["House & Garden","Studio website","Country Life","The Times"])},
    ]
    if i in (3,8,14):
        sig.insert(0,{"date":d(6),"type":"Team change","text":f"{senior} joined as senior designer from {names[(i+5)%25]}","source":"LinkedIn"})
    tp=[
     f"Ask {principal.split()[0]} about the {random.choice(['new hotel','country house','Mayfair'])} project on their Instagram",
     f"Their style suits the {random.choice(BOOKS)}: offer a library update",
     random.choice(["Invite the junior team to a lunch-and-learn on performance linens","Mention fire-certified options for hospitality work","Ask which workroom they use for curtains"]),
    ]
    studio_next = {"nextAction":"","nextDate":""}
    if eng==0: studio_next={"nextAction":"Find a warm introduction","nextDate":f(random.randint(2,20))}
    elif eng in (1,2): studio_next={"nextAction":random.choice(["Invite to January breakfast","Offer a lunch-and-learn","Send personal note on press feature"]),"nextDate":random.choice([d(2),f(0),f(5)])}
    doc = {
      "name":nm,"example":True,"website":slug+".example","area":random.choice(AREAS),"projectType":ptype,"style":random.choice(STYLES),
      "businessType":btype,"consent":consent,"addedOn":d(20) if i in (20,21) else d(240),
      "people":people,"lists":lists,"tierOverride":None,
      "workrooms":random.sample(WORKROOMS,2),"brands":random.sample(RIVALS,3),
      "library":[{"book":b,"current":random.random()>.4} for b in random.sample(BOOKS,random.randint(0,3))] if eng>=2 else [],
      "talkingPoints":tp,"signals":sig,"projects":projects,"account":acct,
      "timeline":sorted(tl,key=lambda x:x["date"],reverse=True),"samples":samples,"opps":opps,"orders":orders,**studio_next,
    }
    if i==16: doc["tierOverride"]={"tier":1,"reason":"Lead designer on a 40-room hotel opening in 2027","date":d(14)}
    docs[f"st-{i+1:02d}"]=doc
os.makedirs(OUT,exist_ok=True)
for k,v in docs.items(): json.dump(v,open(f"{OUT}/{k}.json","w"))
print(len(docs), sum(len(json.dumps(v)) for v in docs.values()))
