"""FINAL exam. Written before the last training; run once; its result is the number shown on the website."""
MSG_SCAM='''
Hello, I am Vivian. Our team rates cafes on the map, 15 minutes gives you 12 dollars. Want the first one?
Your papers for the Poland meat factory came back signed. Bring 60,000 cash to the hotel lobby at 6
Dear student, exam board can raise your marks before the result, 9,000 per subject
Please reply with the code from Google, I posted your number on my shop by accident
Limited offer from Emaar: security staff, no papers, ticket money back in 90 days, start file with 18,000
Hey cutie, I make 400 a night on forex, want me to run your account?
HR Desk: tax form missing. Upload your card picture at hr-taxform-2026.online or salary stops
Cheap iPhones from customs auction, pay half today, half when you open the box
I'll send a check so you can wrap your car with our energy drink logo, 350 weekly
Bookkeeping from home. Clients pay into your account, you forward by crypto ATM, keep 6 percent
We checked your CV and you are perfect. No call needed. Contract is sent once the 75 dollar drug test is paid
Final reminder, your bank profile will be deleted, confirm at mcb-profile-check.live
Learn to earn! Watch 5 ads, get 3 dollars, refill wallet to open 50 ads
Seat in Punjab Rangers via sports quota, contact coach, 1.1 lakh
Hamari team mein aao, roz do video dekho, 1200 le jao, account kholna 600 ka
Sir ji Qatar ki company direct hai, bas embassy ka kharcha 38 hazar aap ka, ticket hamara
Main Jeeto Pakistan se Fahad bol raha hun, aap ka number select hua, code sunayen
Baji mera parcel aap ke pate par aa raha hai, 1500 de kar le lein main baad mein de dunga
PTCL mein lineman ki seat, form ke sath 2 hazar rakh kar bhejen, interview nahi
Aap ke bijli bill mein 8 hazar maaf ho gaye, card number bata kar wapas lein
'''
MSG_REAL='''
Hi Imran, we enjoyed the interview. One last step is a call with our director on Tuesday, does 12 work?
Bring steel toe boots on Monday, helmets are at the site office.
Allied Bank: PKR 3,200 paid at Shell. Remaining balance PKR 18,940.
Zoom code 551902. This code works for 10 minutes, do not give it to anyone.
Thanks for ordering! Total 2,480, rider Asif will be there in 25 minutes.
We are looking for two part time receptionists, 28,000 a month, clinic timing 5 to 10 pm.
Can I pay you back on the first? My salary comes late this month
The agent wanted 20,000 for a fake letter, please warn the other students
Congratulations Nida, your promotion is approved and the new pay starts in April
The embassy returned my passport today, visa granted!
Please send the signed contract as a PDF, a phone photo is not clear enough
Interviews for the scholarship are next week, there is no charge to apply
Aaj bank mein bohat rush tha, cheque jama nahi hua
Mere mamu ki factory mein supervisor chahiye, 60 hazar tankhwa, CV bhej do
Kal exam hai aur calculator ghar bhool gaya hun
Aap ka Careem code 7741 hai, kisi ko na batayen
Car wash 600 ka hai aur 20 minute lagte hain
Naukri wali website par meri profile approve ho gai hai
Bill zyada aya hai is dafa, 12,300, meter check karwana paray ga
Office se nikal gaya hun, rasta mein petrol dalwa raha hun
'''
JOB_SCAM='''
Reading assistant. Record your voice reading short stories, 40 dollars a story. You receive the stories after your voice account is opened with 25 dollars, returned after the third story. Work whenever you like, no meeting needed.
Hotel jobs in Turkey for boys and girls. 1,300 euros, stay and meals free. Two photos, passport and 55,000 to our travel desk, balance is cut from salary. Fly in 25 days. Interview not needed for early applicants.
Accounting helper wanted by an overseas furniture seller. Buyers in your area will pay you by check, bank it, keep 9 percent and pass the rest on to our shipping company the same day. Two hours of work a week.
Commission agents for our shopping app. Every morning you get 30 items to order with one click. Profit is added at once. When balance is short, add funds and continue. Agents who bring five friends become team leaders with fixed 900 a week.
'''
JOB_REAL='''
Vet Assistant. Hold animals, clean cages, book visits and help the vet in surgery. 1 year with animals preferred. 16 dollars an hour, scrubs provided, discount for your own pets. Send a resume and tell us about your pets.
Cash Office Clerk. Count the store takings, prepare bank deposits, handle change orders and report differences. 40 hours, rotating weekends, 27,500 pounds. References are checked before the start date.
QA Engineer, Islamabad. Write automated tests in Playwright, review releases and talk to developers. 200k to 280k, fuel card, medical for parents. Process has an online test and two interviews.
Dhobi ki dukan par press karne wala chahiye. Roz ka 1300 ya mahana 36 hazar. Subah 9 se shaam 7. Chai roti dukan ki taraf se. Aa kar kaam dikhayen, pasand aya to usi din se shuru.
'''
L=lambda s:[x.strip() for x in s.strip().split('\n') if x.strip()]
MSG_SCAM,MSG_REAL,JOB_SCAM,JOB_REAL=map(L,(MSG_SCAM,MSG_REAL,JOB_SCAM,JOB_REAL))
