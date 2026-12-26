"""Phrase pools. A training message = 1-3 phrases joined. Scam messages contain at least one RED phrase;
real messages are built from normal phrases about the same subjects (jobs, money, codes, parcels, visas)."""
import random
from slots import fill,noise
def P(s): return [x.strip() for x in s.strip().split('\n') if x.strip()]
EN_OFFER=P('''
We are hiring online workers from every city
New vacancies at {co} for men and women
{co} needs staff for its online department
You have been chosen for the {role} post
Your number was shortlisted for a home based job
A simple online job is available for you
We need {role} urgently, any age can apply
Work from home with {co}
Remote part time work on your mobile phone
Overseas jobs are open for all trades
I am {name}, HR manager of {co}
This is {name} from the recruitment team
Vacancies in Germany, Italy and Romania
Congratulations, you are hired
Your job letter from {co} is ready
''')
EN_RED=P('''
just pay {fee} as joining charges
a one time registration payment of {fee} is needed
pay the application fee {fee} first
send {fee} to reserve your seat
you need to deposit {fee} to begin work
transfer {fee} for your documents and we start the process
the visa costs {fee}, pay in advance
{fee} is the file charge and it is refundable
send the security amount {fee} and get your letter
pay for the uniform and medical test, total {fee}
courier charges of {fee} must be paid by you
buy the training course for {fee} before joining
activate your account with {fee} to receive tasks
recharge {fee} and withdraw double
you must top up your wallet before the withdrawal
pay the tax first and then your winnings will be released
invest {fee} and receive {pay} after three days
deposit now, profit is guaranteed every day
double your investment in one week without risk
earn {pay} daily by liking videos
get paid {small} for each review or follow
make {pay} a day with one hour of easy work
no skill, no interview, daily payment of {pay}
you can earn up to {sal} a month doing nothing special
simple phone tasks, salary paid every evening
add our manager on Telegram {tg} to get tasks
join the Telegram channel {tg} for payment
the interview happens in Telegram chat
all communication is by text chat only, we do not take calls
write to our receptionist on WhatsApp {wa} to start earning
send a photo of both sides of your ID card and your bank login
tell us your online banking password for salary
share the code that came on your phone
forward the 6 digit OTP to verify your account
give me the PIN of your card to unblock it
confirm your card number and CVV at {url}
your account will be closed, login here {url}
click {url} and enter your bank details to receive the money
we post you a cheque, bank it and send the difference back
use the cheque to buy gift cards and send us the codes
buy iTunes or Steam gift cards for the client
receive money in your account and forward it, 10% is yours
let customers pay into your bank account and send us the cash
collect parcels at your address and reship them
print our labels on the packages and post them overseas
we have a contact inside, no test and no merit
the officer will get you selected, keep it secret
do not tell anybody about this offer
job without test through a source, half payment before
hurry, the offer ends tonight and only few seats remain
this is my new number, my phone is broken, send me {fee} please
I am stuck and need {fee} urgently, will return tomorrow
you won {sal}, pay the delivery and claim the prize
your number won the draw, contact us for the prize money
your parcel is held, pay {small} at {url}
customs is holding your package, settle the fee at {url}
unpaid toll balance, pay now {url}
your loan is approved, send the insurance fee {fee} first
I trade crypto and can show you how to make {pay} daily
my mentor gives signals, everyone in the group earns {pay}
no IELTS and no experience, visa is hundred percent sure
work permit guaranteed or your money back
everyone who sends the form fee is selected
''')
EN_REALJ=P('''
We are looking for a {role} in our {city} office
{co} has an opening for a {role}
Your interview for the {role} post is on {day} at {time}
Thank you for applying to {co}
Please send your CV to {mail}
You can drop your CV at our office before {day}
Please bring your ID card and certificates for the interview
The salary is {fair} per month with medical cover
Working hours are 9 to 6, five days a week
Two years of experience is required
Fresh graduates can also apply
Training is paid by the company
There is no fee for applying
We do not take any money from candidates
Never pay anyone for a job at {co}
All our jobs are listed on {ok}
The first round is a phone call and the second is at the office
The HR manager will call you after shortlisting
You will get your offer letter after the final interview
Please sign the contract and send it back by {day}
Sorry, we have selected another candidate
Your application has been received
You may WhatsApp your CV to {phone}
The company will give you a laptop and an email account
The shift starts at {time} and transport is available
We would like to talk to you about a {role} job, when are you free
Could you please share your portfolio
Your joining date is {day}, please report to the HR office
Overtime is paid as per labour law
Your salary has been transferred, check the payslip in the portal
Please fill the direct deposit form at the HR desk
We pay for your visa and air ticket after you sign the contract
Interview by video call on Google Meet on {day}
The test will be held on {day}, download the roll number slip from the website
''')
EN_REALX=P('''
Your order is on its way and will reach you on {day}
Your parcel was delivered to the reception
Pay {num} in cash to the rider at delivery
Your code is {num}, do not share it with anyone
Our staff will never ask for your PIN or password
{num} was withdrawn from your account at {time}
Your account was credited with {num}
If you did not make this payment call the number on your card
Your bill of {num} is due on {day}
You can pay the bill in the app or at any bank
Your appointment with the doctor is on {day} at {time}
Your flight leaves at {time}, please reach the airport early
I will reach home by {time}
Can you call me when you are free
Let us meet on {day} for lunch
Please return my book tomorrow
I have sent you the notes, check your email
The meeting is moved to {day}
Thanks a lot for your help yesterday
Happy birthday, have a great day
The exam starts at {time}, bring your student card
The semester fee is {num}, pay it at the bank with the challan
Sale starts on {day}, up to 40% off in all stores
Your table for four is booked at {time}
Your complaint has been resolved, thank you for your patience
Please send the invoice, we will pay it this week
I paid the rent, here is the receipt
Your prescription is ready for collection
Your subscription ends on {day}
Your car is ready, the total is {num}
''')
UR_OFFER=P('''
{co} mein nayi bhartiyan shuru
{co} ko {role} ki foran zaroorat hai
online kaam available hai larke aur larkiyon ke liye
ghar baithe asaan kaam
aap ko job ke liye chun liya gaya hai
aap ki naukri pakki ho gai hai
bahar mulk jane ka sunehri mauka
Italy aur Romania ka work visa
mobile par part time kaam
main {name} bol raha hun {co} ke HR se
khushkhabri, aap ka naam list mein aa gaya hai
bina parhai ke naukri
Malaysia aur Qatar mein mazdoor chahiye
''')
UR_RED=P('''
sirf {fee} fees jama karwani hai
pehle {fee} bhejna hoga
form fees {fee} hai, wapas mil jaye gi
{fee} advance de do baqi kaam hone par
registration ke {fee} lagenge
security ke tor par {fee} jama karen
medical aur uniform ke {fee} bhej dein
visa ki file ke liye {fee} pehle dene honge
letter lene ke liye {fee} transfer karo
account activate karne ke liye {fee} dalo
Easypaisa ya JazzCash par {fee} bhej kar screenshot send karo
paise bhejte hi kaam shuru ho jaye ga
{fee} lagao aur {pay} rozana kamao
paisa double, koi nuqsan nahi
invest karo aur har hafte munafa lo
rozana {pay} kamao mobile se
video dekho aur paise kamao
har like ke {small} milen ge
kuch karna nahi bas copy paste, mahana {sal}
bina test aur bina interview ke seat pakki
officer se setting hai, bharti pakki
safarish se kaam ho jaye ga, {fee} lagen ge
yeh baat kisi ko mat batana
aap ka inam nikla hai, {sal} jeet liye
gaari aur {sal} ka inam lene ke liye call karo {phone}
inam lene ke liye pehle tax jama karwao
aap ke mobile par code aya hai woh batao
jo OTP aaya hai woh mujhe send karo
apna ATM PIN aur card number batao
account band hone se bachane ke liye PIN bhejo
aap ka account band kar diya jaye ga, code batao
shanakhti card ki tasveer aur bank ka password bhejo
is link par click kar ke bank ki details do {url}
imdad ke {sal} manzoor ho gaye, CNIC aur code bhejo
mera phone kharab hai, naye number par {fee} bhej do
main musibat mein hun jaldi {fee} bhejo kal lauta dunga
cheque aye ga, cash karwa ke paise aage bhej dena
aap ke account mein paise ayen ge, kuch rakh kar baqi bhej dena
Telegram par aao, wahan task milen ge {tg}
interview sirf chat par ho ga
WhatsApp par message karo aur aaj se kamai shuru {wa}
aaj aakhri din hai jaldi paise jama karao
seats thori hain foran fees bhejo
visa 100% lagega warna paise wapas
IELTS nahi chahiye, bas {fee} do
courier ke {fee} pehle bhej dein phir letter mile ga
agent ko aadhi raqam pehle deni hogi
saman ke liye {fee} pehle bhejo, packing ka kaam ghar aa jaye ga
''')
UR_REALJ=P('''
hamare office ko {role} chahiye, {city}
{role} ki jagah khali hai, tajurba do saal
tankhwa {fair} mahana hogi
aap ka interview {day} ko hai, {time} baje
CV aur asal documents sath le aayen
apni CV {mail} par email kar dein
koi fees nahi hai, form muft milega
hum kisi se paise nahi lete
naukri ke naam par paise mangne walon se bachen
kaam subah nau se shaam cheh baje tak hai
training company ki taraf se free hai
aap ki darkhwast mil gai hai, hum jald rabta karen ge
is dafa aap select nahi hue, agli dafa koshish karen
offer letter HR ke daftar se le lein
{day} se duty par aa jayen
office aa kar manager se milen
fresh larke bhi aa sakte hain, hum sikha denge
khana aur rihaish company degi
baat cheet ke liye {phone} par call kar lein
CV WhatsApp kar dein phir hum interview ke liye bulayen ge
tankhwa har mahine bank mein aye gi
chutti Sunday ko hoti hai
test {day} ko hai, roll number slip website se le lein
shanakhti card ki copy joining par jama karwani hai
''')
UR_REALX=P('''
main ghar pohanch gaya hun
kal milte hain phir baat karte hain
aap ka order {day} ko pohanch jaye ga
rider ko {num} rupay de dena
yeh code kisi ko na dena
bank kabhi aap se PIN ya OTP nahi mangta
aap ke account se {num} rupay nikale gaye
aap ke account mein {num} rupay aa gaye hain
bill ki aakhri tareekh {day} hai
fees ka challan bank mein jama karwa do
abbu ne kaha hai ke jaldi ghar aao
mujhe notes bhej do kal paper hai
kal chutti hai university band hai
shaadi {day} ko hai zaroor aana
tumhare paise kal de dunga
mera bhai naye office ja raha hai, bohat khush hai
gari theek ho gai hai, {num} rupay lage
sabzi aur doodh le aana
doctor ne {time} baje bulaya hai
match dekhne aa rahe ho kya
load bhejo yaar mera balance khatam hai
internet ka bill maine de diya hai
sir ne assignment ki date barha di hai
''')
def make(r):
    ur=r.random()<.5; O,R,J,X=(UR_OFFER,UR_RED,UR_REALJ,UR_REALX) if ur else (EN_OFFER,EN_RED,EN_REALJ,EN_REALX)
    y=int(r.random()<.5)
    if y:
        k=r.random();L=[r.choice(R)]
        if k<.55: L=[r.choice(O)]+L
        if r.random()<.45: L+=[r.choice(R)]
        if r.random()<.25: L.insert(0,r.choice(J))
    else:
        a=J if r.random()<.6 else X;L=[r.choice(a) for _ in range(r.choice([1,1,2,2,3]))]
        if a is J and r.random()<.12: L.insert(0,r.choice(O[:8]))
    sep=r.choice(['. ','. ','. ',', ',' ','\n','! ']);t=sep.join(s[0].upper()+s[1:] if sep in'. \n! ' and len(sep)>1 else s for s in L)
    return noise(fill(t,r),r),y
