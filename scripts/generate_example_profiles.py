import json, glob, os, random, sys, datetime as dt
random.seed(11)
S = sys.argv[1]; OUT = S + '/profiles'; os.makedirs(OUT, exist_ok=True)
T = dt.date(2026,11,26)
d = lambda n: (T - dt.timedelta(days=n)).isoformat()
studios = {os.path.basename(f)[:-5]: json.load(open(f)) for f in sorted(glob.glob(S+'/end/studios/*.json'))}
RIVALS = ["Hartwell & Lowe","Maison Ferrand","Ashdown Textiles","Corvin Weaving","Delaunay Soieries","Pemberton Mills"]
PRODUCTS = {"Hartwell & Lowe":["Ravenscourt Damask","Hartwell Plain Linen","Ludgate Velvet"],"Maison Ferrand":["Ferrand Toile de Jouy","Sauveterre Stripe"],"Ashdown Textiles":["Ashdown Wool Bouclé","Downland Check"],"Corvin Weaving":["Corvin Herringbone","Highland Tweed"],"Delaunay Soieries":["Delaunay Silk Taffeta","Moiré Antique"],"Pemberton Mills":["Pemberton Ticking","Mill Linen Union"]}
PUBS = ["House & Garden","The World of Interiors","ELLE Decoration","Country Life","House Beautiful","The Telegraph Magazine","Homes & Gardens","Financial Times, House & Home"]
THEMES = [["Country house drawing rooms","layered pattern","antique textiles"],["Tonal linen schemes","natural plaster","oak joinery"],["Saturated colour","maximalist pattern drenching","bespoke upholstery"],["Hotel public spaces","performance fabrics","bar and restaurant interiors"],["Georgian restoration","heritage colours","period detail"],["Bedrooms and headboards","stripes and checks","curtain detailing"]]
OTHER_STUDIOS = [s['name'] for s in studios.values()]
FIRST = ["Hattie","Leo","Mira","Cosmo","Tilly","Arlo","Bea","Rafa"]; LAST = ["Grant","Mercer","Lisle","Payne","Rowe","Tait"]
for i,(sid,s) in enumerate(studios.items()):
    lim = s['businessType'] in ('Limited company','LLP')
    big = len([l for l in s['lists']]) >= 4
    tp = THEMES[i % len(THEMES)]
    handle = '@' + s['website'].split('.')[0].replace('-','') + '_example'
    followers = random.randint(4,90)*1000 + random.randint(0,999)
    prev = int(followers * random.uniform(.93,.995))
    rival_used = random.sample(RIVALS, 3)
    # instagram
    posts = []
    for k in range(4):
        b = random.choice(rival_used)
        posts.append({"date": d(2+k*6+random.randint(0,4)), "caption": random.choice(["Drawing room finished this week","Detail from a Cotswold project","On site in Chelsea","Sample day in the studio","Headboard detail","Morning light in the library"]) , "tags":[b] if random.random()>.35 else [], "likes": random.randint(150, 2400)})
    summary = f"Posts about {tp[0].lower()} with {tp[1]} and {tp[2]}. {sum(1 for p in posts if p['tags'])} of the last {len(posts)} posts tag a fabric house, most often {max(rival_used, key=lambda b: sum(b in p['tags'] for p in posts))}."
    # company
    company = None
    if lim:
        ytype = "LLP" if s['businessType']=='LLP' else "Private limited company"
        acct = "Full" if big else random.choice(["Small (no profit and loss filed)","Micro-entity"])
        turnover = random.randint(18,92)*100000 if acct=="Full" else None
        company = {"number": f"EX{100000+i*3917:06d}", "type": ytype, "incorporated": f"{random.randint(2004,2021)}-{random.randint(1,12):02d}-{random.randint(1,28):02d}",
          "status": "Active", "yearEnd": random.choice(["31 March","30 June","31 December"]), "accountsType": acct,
          "turnover": turnover, "turnoverPrev": int(turnover*random.uniform(.8,1.1)) if turnover else None,
          "netAssets": random.randint(-2,40)*10000, "employees": random.randint(4,28) if acct!="Micro-entity" else random.randint(2,9),
          "lastAccounts": d(random.randint(40,300)), "nextDue": (T+dt.timedelta(days=random.randint(20,260))).isoformat(),
          "directors": [{"name": p['name'], "appointed": d(random.randint(400,4000))} for p in s['people'] if p['role'] in ('Principal',)] }
    # team with moves
    team = [{"name":p['name'],"role":p['role'],"since":d(random.randint(120,2600)),"from":"","status":"current"} for p in s['people'] if p['role']!='Accounts']
    changes = []
    if i in (3,8,14):  # matches the team-change signals in the sales data
        src = OTHER_STUDIOS[(i+5)%25]
        team[1]['from'] = src; team[1]['since'] = d(6)
        changes.append({"date":d(6),"source":"LinkedIn","type":"Team move","text":f"{team[1]['name']} joined as senior designer from {src}. Worth contacting both studios."})
    if i in (5,12,20):
        gone = {"name": random.choice(FIRST)+" "+random.choice(LAST), "role":"Senior designer","since":d(1500),"from":"","status":"left","leftTo":OTHER_STUDIOS[(i+9)%25],"leftOn":d(19)}
        team.append(gone)
        changes.append({"date":d(19),"source":"Studio website","type":"Team move","text":f"{gone['name']} has left for {gone['leftTo']}. Team page updated."})
    if company and company['turnover'] and i % 2 == 0:
        changes.append({"date":company['lastAccounts'],"source":"Companies House","type":"Financials","text":f"Accounts filed for the year to {company['yearEnd']}: turnover £{company['turnover']:,}, up from £{company['turnoverPrev']:,}." if company['turnover']>=company['turnoverPrev'] else f"Accounts filed: turnover £{company['turnover']:,}, down from £{company['turnoverPrev']:,}."})
    elif company:
        changes.append({"date":company['lastAccounts'],"source":"Companies House","type":"Financials","text":f"{company['accountsType']} accounts filed. Turnover not published."})
    # press
    press = []
    for k in range(random.randint(1,3)):
        pr = {"date": d(random.randint(5,240)), "publication": random.choice(PUBS), "headline": random.choice(["A Georgian rectory, gently brought back","Inside a colourful Notting Hill family house","The new hotel quietly reinventing the townhouse","How to layer pattern like a professional","A Cotswold farmhouse with a sense of history","Twelve designers to watch"]), "project": random.choice(["Norfolk rectory","Holland Park townhouse","Hotel on the Strand","Cotswold farmhouse","—"]), "ourFabric": random.random()<.15, "credits": random.sample(rival_used,2)}
        press.append(pr)
    press.sort(key=lambda x:x['date'], reverse=True)
    if press[0]['date'] >= d(60):
        changes.append({"date":press[0]['date'],"source":press[0]['publication'],"type":"Press","text":f"Featured: \"{press[0]['headline']}\". Credits {', '.join(press[0]['credits'])}."})
    changes.append({"date":posts[0]['date'],"source":"Instagram","type":"Instagram","text":f"{len([p for p in posts if p['date']>=d(30)])} posts in the last 30 days. Followers {followers:,} ({'+' if followers>=prev else ''}{followers-prev:,} in 90 days)."})
    if i % 4 == 1:
        changes.append({"date":d(random.randint(3,25)),"source":"Studio website","type":"Website","text":"Two new projects added to the website portfolio."})
    # suppliers seen
    sup = []
    for p in posts:
        for b in p['tags']: sup.append({"brand":b,"product":random.choice(PRODUCTS[b]),"project":"Instagram post","source":"Instagram tag","date":p['date']})
    for pr in press:
        for b in pr['credits']: sup.append({"brand":b,"product":random.choice(PRODUCTS[b]),"project":pr['project'] if pr['project']!='—' else 'Magazine feature',"source":pr['publication'],"date":pr['date']})
    for k in range(2):
        b=random.choice(rival_used); sup.append({"brand":b,"product":random.choice(PRODUCTS[b]),"project":random.choice(["Kensington house","Mayfair flat","Country house"]),"source":"Studio website credits","date":d(random.randint(30,300))})
    sup.sort(key=lambda x:x['date'], reverse=True)
    changes.sort(key=lambda x:x['date'], reverse=True)
    prof = {"example":True,
      "sources":{"companiesHouse":{"checked":d(1) if company else "","status":"ok" if company else "Not registered (sole trader or partnership)"},
                 "instagram":{"checked":d(0),"status":"ok"},"website":{"checked":d(2),"status":"ok"},"press":{"checked":d(0),"status":"ok"},
                 "linkedin":{"checked":d(random.randint(3,30)),"status":"Checked by hand"}},
      "instagram":{"handle":handle,"followers":followers,"followers90dAgo":prev,"postsLast30":len([p for p in posts if p['date']>=d(30)]),"summary":summary,"themes":tp,"latest":posts},
      "website":{"url":s['website'],"projectsListed":random.randint(8,40),"lastChanged":d(random.randint(3,60))},
      "company":company,"team":team,"suppliers":sup,"press":press,"changes":changes,"refreshRequested":""}
    json.dump(prof, open(f"{OUT}/{sid}.json","w"))
print(len(studios), "profiles written")
