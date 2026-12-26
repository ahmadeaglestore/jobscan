import random,re
CO='Amazon,Google,Nestle Pakistan,Unilever,Jazz,Telenor,PTCL,Daraz,Foodpanda,Engro,Habib Bank,Meezan Bank,Systems Limited,TCS,K-Electric,Pepsi,Emirates,Walmart,Tesco,Accenture,Deloitte,Infosys,Shopify,Bayer,Samsung,Coca Cola,Packages Mall,Al Noor Traders,Bright Future Consultants,Global Tech Solutions,Star Marketing,Prime HR Services,Sunrise Textiles,Blue Sky Logistics,Zameen,Careem,UBL,Khaadi,Interloop,Netsol'.split(',')
ROLE='accountant,sales officer,data entry operator,web developer,graphic designer,customer service agent,receptionist,HR assistant,civil engineer,nurse,teacher,store manager,marketing executive,software engineer,office assistant,computer operator,content writer,warehouse supervisor,electrician,chef,driver,security guard,business analyst,lab technician'.split(',')
NAMES='Sarah,Ali Raza,Kevin,Mr Imran,Emily Watson,Bilal Ahmed,Fatima,Daniel,Ayesha Khan,Usman,Linda,Rashid Mehmood,Priya,Hassan,Grace Miller,Zain,Mr Tariq,Olivia,Kashif,Sana'.split(',')
CITY='Lahore,Karachi,Islamabad,Rawalpindi,Faisalabad,Multan,Peshawar,Sialkot,Dubai,London,Manchester,Toronto,Chicago,Austin,Delhi,Mumbai,Sydney,Gujranwala,Quetta,Hyderabad'.split(',')
DAY='Monday,Tuesday,Wednesday,Thursday,Friday,Saturday,the 12th,15 March,10 January,the end of this month,30 June'.split(',')
BADU='bit.ly/{w}{n},http://{w}-jobs.xyz/{n},tinyurl.com/{w}{n},https://{w}hiring.top/form,http://apply-{w}.online/?id={n},cutt.ly/{w},https://{w}-career.site/verify,http://{w}.click/{n}'.split(',')
W='amazon,daraz,quickjob,easywork,payment,claim,bonus,dhl,bank,jobcard,visa,earn,update,canada'.split(',')
OKU='careers.{c}.com,https://www.{c}.com/careers,www.{c}.com.pk/jobs,https://jobs.lever.co/{c},https://boards.greenhouse.io/{c},{c}.com'.split(',')
def money(r,lo,hi):
    c=r.choice(['Rs','Rs','PKR','rs','$','$','₹','£','AED','€']); f={'$':1/180,'£':1/220,'€':1/200,'AED':1/60,'₹':1/2.6}.get(c,1)
    v=r.uniform(lo,hi)*f; v=int(v) if v<30 else int(round(v,-1 if v<1000 else -2)); s=f'{v:,}' if r.random()<.5 else str(v)
    k=r.random()
    if c in('Rs','PKR','rs'): 
        return s+' '+r.choice(['rupees','rupay','rs','/-','PKR']) if k<.35 else (f'{c} {s}' if k<.6 else f'{c}. {s}' if c=='Rs' and k<.8 else f'{c}{s}') if v%1000 or k<.8 else f'{v//1000}k'
    if c=='AED': return s+' AED'
    return c+s if k<.8 or c!='$' else s+(' dollars' if k<.9 else ' USD')
def fill(t,r):
    c=r.choice(CO);cs=re.sub('[^a-z]','',c.lower());w=r.choice(W);n=r.randint(10,9999)
    ph=r.choice([lambda:'03%02d-%07d'%(r.randint(0,49),r.randint(0,9999999)),lambda:'03%02d%07d'%(r.randint(0,49),r.randint(0,9999999)),lambda:'+92 3%02d %07d'%(r.randint(0,49),r.randint(0,9999999)),lambda:'+1 %d %d %d'%(r.randint(201,989),r.randint(200,999),r.randint(1000,9999)),lambda:'+44 7%09d'%r.randint(0,999999999)])()
    dig=re.sub(r'\D','',ph)
    d=dict(co=c,role=r.choice(ROLE),name=r.choice(NAMES),first=r.choice(NAMES).split()[-1],city=r.choice(CITY),day=r.choice(DAY),time=r.choice(['10 am','11:30','2 pm','3:00 PM','9:30 am','4 baje','12']),
      phone=ph,wa=r.choice(['wa.me/'+dig,'https://wa.me/'+dig,'http://wa.me/'+dig,ph]),tg=r.choice(['@','t.me/','https://t.me/'])+r.choice(['hr_','job_','task','recruit_','manager_'])+r.choice(NAMES).split()[-1].lower()+str(r.randint(1,99)),
      url=r.choice(BADU).format(w=w,n=n),ok=r.choice(OKU).format(c=cs),mail=r.choice(['hr@','careers@','jobs@','recruitment@'])+cs+r.choice(['.com','.com.pk','.pk','.co.uk']),
      free=r.choice(['hr.','jobs','hiring','manager.'])+cs+str(r.randint(1,999))+r.choice(['@gmail.com','@outlook.com','@yahoo.com','@hotmail.com']),
      fee=money(r,500,45000),small=money(r,50,900),pay=money(r,1500,25000),sal=money(r,60000,900000),fair=money(r,25000,250000),num=str(r.randint(300,60000)))
    return re.sub(r'\{(\w+)\}',lambda m:str(d[m.group(1)]),t)
def noise(t,r):
    k=r.random()
    if k<.12: t=t.upper()
    elif k<.35: t=t.lower()
    if r.random()<.25: t=re.sub(r'[.,!?]','',t) if 'http' not in t and '.' not in re.sub(r'\.(\s|$)','',t) else t
    if r.random()<.15: t=t+r.choice(['!!','...',' 👍',' Thanks',' Regards',' 🙏'])
    if r.random()<.2:
        w=t.split();i=r.randrange(len(w))
        if len(w[i])>4 and w[i].isalpha(): j=r.randrange(1,len(w[i])-1);w[i]=w[i][:j]+w[i][j+1:]
        t=' '.join(w)
    return t
