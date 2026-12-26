"""Messages written by hand for this project (English and Roman Urdu).
SCAM = common job / money scams.  REAL = normal messages that look similar, so the model
cannot simply learn "job" or "WhatsApp" or "fee" = scam.   {slots} are filled with random values."""
SCAM='''
Hello, I am {name} from {co} HR department. We are hiring part time online workers. Daily salary {pay}. No experience needed. Contact us on WhatsApp {wa}
Hi! Your resume has been selected by our recruitment team. Work 1-2 hours a day on your phone and earn {pay} daily. Reply YES or add me on WhatsApp {phone}
Dear candidate, congratulations! You are selected for {role} at {co}. Please pay the registration fee of {fee} to confirm your seat. Account number will be shared.
Your job at {co} is confirmed. To receive your offer letter kindly deposit {fee} as refundable security. {phone}
We need 50 people to like YouTube videos. Each like pays {small}. Payment is instant. Join our Telegram group {tg}
Simple task: follow Instagram accounts and send screenshot, you get {small} for each task. First payment today. Telegram: {tg}
Part time job! Rate hotels on Google Maps and earn {pay} per day. Work from home. Message our receptionist on Telegram {tg}
Good day, I'm {name}, a recruiter at {co}. We have a remote optimisation job, 40 minutes a day, paid in USDT. Are you interested?
You will complete 40 app optimisation tasks a day. Deposit {fee} to unlock the premium tasks and withdraw your commission with 30% profit.
Congratulations your visa for Canada has been approved. Pay {fee} processing charges today to receive your work permit. {name}, immigration consultant
Dubai jobs! Free visa, free ticket, salary {pay}. No interview, no degree. Only {fee} medical fee. Call now {phone}
Urgent requirement in Qatar and Saudi Arabia, helpers, drivers, packers. Send passport copy and {fee} advance for visa stamping. Limited seats
{co} is hiring. Salary {sal} per month. Click the link and fill the form with your bank details to receive joining bonus {url}
Dear applicant, your application is shortlisted. Complete your verification by entering your card details here {url} within 24 hours
FINAL NOTICE: your job application will be cancelled. Verify your identity and OTP now {url}
Work from home data entry job. Type 50 pages and earn {pay}. Registration charges {fee} only. Laptop will be given free.
Online typing work available, weekly payment {pay}. Pay {fee} for training material and ID card. 100% genuine company, trusted since 2015
We are looking for mystery shoppers. We will send you a cheque, deposit it, keep {small} and send the rest by gift cards to our vendor.
You are hired as payment processing agent. Money will come in your bank account, you keep 10% and forward the balance by Western Union.
Receive parcels at your home, repack and post them with our labels. {pay} per package. No interview needed, start today.
Buy your office equipment with the cheque we send you. The remaining money must be sent to our approved vendor by Zelle today.
Interview will be held on Telegram only. Add our hiring manager {tg} and send code JD-4471 to start the text interview
Our HR manager will interview you by text chat on Google Hangouts. Have your bank name and account ready for payroll set up.
Kindly send your full name, date of birth, social security number, bank login and a photo of your ID card front and back to get the offer letter
Hi, is this Anna? Sorry wrong number. You seem nice. I make good money trading crypto, I can teach you and you can earn {pay} a day
Join our VIP investment group. Double your money in 7 days, guaranteed profit. Minimum deposit {fee}. Message {phone}
Become financially free! Join my team, invest only {fee} and refer 3 friends to earn {pay} weekly. No boss, no limits
Amazon job offer: earn {pay} per day at home, only 18+ can apply. Contact on WhatsApp {wa}
Flipkart, Daraz and Amazon merchants need order boosters. Commission is paid the same day. Click {wa}
Warehouse staff needed immediately, {sal} weekly, no interview. Send {fee} for background check to hold your position.
Your profile has been recommended by several online recruitment companies. We offer flexible remote work, {pay} for 60 minutes. Age 25 or above.
Government job openings, no test, direct joining letter. Pay half now and half after joining. Contact agent {phone}
Bank jobs available without test and interview. Guaranteed appointment letter in 3 days. Fee {fee}. Serious people inbox me
Army jobs direct recruitment through officer reference. Only {fee}. Confidential, do not tell anyone
Your parcel is on hold because of a wrong address. Pay {small} redelivery fee here {url}
Dear customer your bank account is blocked. Update your details now {url} or your account will be closed
Your {co} account has been suspended due to unusual activity. Login at {url} to restore access
You have won {sal} in the lucky draw. To claim your prize send your name, CNIC and {fee} tax to {phone}
Your ATM card will be blocked today. Share the 6 digit code you received to keep it active
Hi Mum, I broke my phone, this is my new number. Can you send {fee} urgently? I will pay you back tomorrow
Toll unpaid. Pay {small} now to avoid a late penalty {url}
You are owed a tax refund of {sal}. Submit your bank details here {url}
Your loan of {sal} is approved without documents. Pay {fee} insurance first and money will be in your account in 10 minutes
Earn while you sleep! AI trading bot gives {pay} daily. Limited spots, register now {url}
URGENT HIRING!!! Easy money, no skills, no boss, work from mobile. {pay} per day guaranteed!!! Inbox now
Ladies and students can earn from home. Just copy paste ads. {pay} weekly. Joining fee {fee}, refund after first salary
Dear job seeker, HR of {co} has chosen you. Salary {sal} plus accommodation. Send {fee} by Easypaisa for form processing
Only today! First 20 people who send {fee} will get the {co} job card. Hurry up seats are filling
Before your first day you must buy the training kit for {fee}. We refund it with your first pay.
We do not need any documents or interview, your payment starts immediately after you send the activation amount {fee}
The company will pay you {pay} per hour for liking products. Withdraw after recharging your account with {fee}.
I'm project manager at {co}. We are hiring a team, you can work from home, daily salary {pay}, understand WhatsApp {wa}
Hello dear, we saw your CV on Indeed. Very easy job, {pay} each day. Please contact Mr {name} on WhatsApp to accept the position
Assalam o alaikum, {co} mein online job available hai. Rozana {pay} kamayen. Sirf {fee} registration fee. WhatsApp {phone}
Mubarak ho! Aap ki job {co} mein confirm ho gai hai. Offer letter ke liye {fee} jama karwayen Easypaisa {phone}
Ghar baithe kamayen {pay} rozana. Koi experience nahi chahiye. Abhi WhatsApp karen {phone}
Online typing ka kaam. 1 page ke {small}. Pehle {fee} security fee deni hogi jo wapas ho jaye gi
Dubai ka visa free, ticket free, tankhwa {sal}. Sirf medical fee {fee}. Passport ki copy bhejen {phone}
Saudi Arabia ke liye helper aur driver chahiye. Interview nahi hoga. Aadhi fees pehle aadhi baad mein. Agent {name} {phone}
Bank ki naukri bina test bina interview. {fee} mein pakki job. Rabta karen {phone}
Sarkari naukri lagwa ke denge, 100% guarantee. Paise kaam hone ke baad, sirf {fee} advance. Kisi ko batana nahi
Fauj mein bharti ho rahi hai, meri officer se baat hai. {fee} do aur letter le lo
YouTube video like karo aur {small} fi video kamao. Payment foran. Telegram join karo {tg}
Task complete karo aur paise kamao. Pehle {fee} recharge karo phir {pay} withdraw karo
Aap ka number lucky draw mein nikla hai, {sal} ka inam. Lene ke liye {fee} tax bhejen aur CNIC number batayen
Jeeto Pakistan ki taraf se aap ko car aur {sal} inam mila hai. Is number par call karen {phone}
BISP Ehsaas program se aap ke {sal} manzoor hue hain. Apna shanakhti card number aur OTP bhejen
Aap ka Easypaisa account band ho raha hai. Apna PIN code batayen taake account chalu rahe
Aap ka bank account block ho gaya hai. Foran is link par ja kar details update karen {url}
Main {co} se bol raha hun, aap ko ek code aya hoga woh mujhe bata den warna account band ho jaye ga
Students aur khawateen ke liye behtareen mauka. Mobile se kaam karen aur {pay} hafta kamayen. Joining fee sirf {fee}
Investment sirf {fee} aur 7 din mein double. Bilkul halal aur guaranteed. Group join karen {wa}
Bhai job pakki hai, bas {fee} JazzCash kar do form aur ID card ke liye, kal se joining
Data entry ki job, mahana {sal}, laptop company degi. Laptop ki security {fee} pehle jama karwani hogi
Canada work permit 30 din mein. IELTS ki zaroorat nahi. Pehle {fee} file charges. Seats limited hain jaldi karen
Company aap ko {co} ka appointment letter TCS karegi, courier charges {fee} is number par bhej den {phone}
Amazon par product review ka kaam hai. Rozana {pay}. Apna bank account aur CNIC ki tasveer bhejen
Naukri ki talash hai? Ab pareshani khatam. {pay} daily bina kisi mehnat ke. Sirf aaj ke liye offer. Link {url}
Hamari company aap ko cheque bhejegi, aap cash karwa kar 10% rakh len aur baqi hamen bhej den
Interview sirf Telegram par hoga, apna naam aur bank details {tg} par bhejen
Apply karne ke liye pehle {fee} bhejen, phir form bheja jaye ga. Fee non refundable hai
Aaj hi {fee} jama karwao aur kal se {co} mein duty shuru. Bina parhai ke bhi chalega
Packing ka kaam ghar par, pencil aur sabun packing. {sal} mahana. Material ke liye {fee} advance bhejen
Aapki CV select ho gayi hai. HR se WhatsApp par baat karein {wa}. Roz ke {pay} milenge, sirf 1 ghanta kaam
'''
REAL='''
Hi {first}, thank you for applying to {co}. We would like to invite you to an interview on {day} at {time} at our {city} office. Please reply to confirm.
Dear {first}, your interview for {role} is scheduled for {day} at {time}. Please bring your CV and original documents. No fee is charged at any stage.
Hi {first}, this is {name} from {co}. I came across your profile and think you may fit our {role} opening. Would you be open to a short call this week?
Thank you for your interest in the {role} position. After careful review we have decided to move forward with other candidates. We wish you the best.
We have received your application for {role}. If your experience matches our needs, our team will contact you within two weeks.
Reminder: your technical interview with {co} is tomorrow at {time} on Google Meet. The link is in the calendar invite.
Hi {first}, can you share your expected salary and notice period? We will then schedule a call with the hiring manager.
We are hiring a {role} in {city}. Salary {fair} per month, 5 days a week. Send your CV to {mail}. {co} never asks candidates for money.
{role} required for our {city} office. Two years of experience preferred. Email your resume to {mail} before {day}.
Part time shop assistant needed in {city}, weekends only, {fair} a month. Drop your CV at the counter or WhatsApp it to {phone}.
Hiring delivery riders in {city}. Own bike and licence needed. Visit our office with your CNIC copy on {day}. Training provided.
Entry level position, no experience required, full training provided. Apply on our careers page {ok}
Beware of fake job offers. {co} does not charge any registration or processing fee. Apply only through {ok}
Please note that we will never ask you to pay for an interview, a visa or an offer letter. If someone does, report it to us.
Attached is your offer letter. Please review it, sign it and return it by {day}. Let me know if you have any questions.
Welcome to {co}! Your first day is {day}. Please bring two photos, your ID card copy and educational certificates to the HR office.
For payroll please fill in the direct deposit form on the employee portal after you sign in with your company account.
Your salary for this month has been credited to your account. Contact HR if you see any difference.
Your payslip is available on the employee portal. Regards, Payroll team {co}
Hi, are you still looking for a job? My uncle's company needs an accountant, you can send him your CV if you like.
Remote {role} role, {fair} a month, full time contract. The process has two video interviews and a short test. Apply at {ok}
Hi {first}, following up on our call yesterday. I have shared your profile with the client and will update you by {day}.
Your OTP is 482913. Do not share it with anyone. The bank will never ask for this code.
{co}: Rs. {num} was debited from your account at {time}. If this was not you, call the helpline printed on the back of your card.
Your order has been shipped and will arrive on {day}. Track it in the app.
Your parcel will be delivered today between {time} and 6 pm. Please keep the exact amount ready.
Your appointment is confirmed for {day} at {time}. Reply C to cancel.
Your electricity bill of Rs {num} is due on {day}. Pay through any bank or app before the due date.
Class is cancelled today, sir said we will have it on {day}. Bring your assignment.
Are you coming to the office today? The meeting starts at {time}.
Please send me the report before {time}, the client is waiting.
Can you pay the internet bill today? I will give you the money in the evening.
Hey, I got the job! Starting on {day}. Thanks for helping me with the interview.
I earned my first freelance payment today, {fair}. The client was really happy.
Lunch at {time}? The new place near the office is good.
Sale: flat 30% off on winter clothes in all {city} outlets until {day}. T&C apply.
Your subscription will renew on {day}. You can manage it in the settings of your account.
Mom, I reached home safely. Will call you at night.
The university has announced the results. You can check them on the student portal.
Admission fee for the next semester is Rs {num}. Pay it at the bank with the printed challan before {day}.
Job fair at the university on {day}, 30 companies are coming. Entry is free. Bring printed CVs.
We are looking for interns for the summer. Stipend {fair}. Final year students can apply through the placement office.
Your background check is complete, at no cost to you. HR will contact you about the start date.
The company will provide your laptop on the first day. Nothing needs to be bought by you.
This position is on site in {city}. Medical, provident fund and annual leave are included. Applicants must have a valid licence.
Assalam o alaikum {first}, aap ka interview {day} ko {time} baje hai. Apni CV aur documents sath layen. Shukriya, HR {co}
Aap ki application mil gai hai. Shortlist hone par aap ko email ya call ki jaye gi.
Hamen {city} mein {role} ki zaroorat hai. Tankhwa {fair} mahana. CV is email par bhejen {mail}
Dukan ke liye larka chahiye, {fair} mahana, subah 10 se raat 8 tak. Khud aa kar milen, {city}
Interview ke liye koi fees nahi hai. Agar koi paise mange to hamen foran batayen.
Hoshiyar rahen, {co} kabhi bhi naukri ke liye paise nahi mangti. Sirf hamari website se apply karen {ok}
Bhai meri job lag gai hai {co} mein, {day} se join karna hai. Dua karna
Yaar CV bhej do, mere office mein {role} ki jagah khali hai. Main HR ko de dunga
Kal office aana hai ya ghar se kaam karna hai? Boss ne kya kaha
Tankhwa aa gai hai, sham ko milte hain
Salary is dafa late aye gi, HR ne email ki hai ke {day} tak mil jaye gi
Bhai ghar aate hue doodh aur roti le aana
Kal {time} baje class hai, assignment sath lana mat bhoolna
Aap ka parcel aaj {time} baje tak deliver ho jaye ga. Raqam {num} rupay tayyar rakhen
Aap ka OTP 733120 hai. Yeh code kisi ko na batayen, bank ka numainda kabhi code nahi mangta
Ammi main pohanch gaya hun, raat ko call karunga
Bijli ka bill {num} rupay hai, {day} aakhri tareekh hai. App se jama kar dena
University ki fees {num} hai, challan bank mein jama karwana hai {day} se pehle
Mujhe kal ke {num} rupay wapas kar dena, bike theek karwani hai
Delivery rider chahiye {city} ke liye, apni bike aur licence zaroori hai. {day} ko office aa kar form bharen, form muft hai
Teacher ki zaroorat hai, school {city} mein hai. Interview {day} ko {time} baje. Asal documents sath layen
Aap ki leave approve ho gai hai. {day} ko wapas duty par aa jayen
Meeting {time} baje hai, sab log waqt par aa jayen. Client bhi ho ga
Freelancing seekhni hai to YouTube par free course dekh lo, paise dene ki zaroorat nahi
Kya aap ab bhi job dhoond rahe hain? Mere dost ki company mein accountant chahiye, CV email kar dein
Interview acha hua, unhon ne kaha hai ke agle hafte batayen ge
Training company khud degi aur pehle mahine se poori tankhwa milegi. Office {city} mein hai
'''
def L(s): return [x.strip() for x in s.strip().split('\n') if x.strip()]
SCAM,REAL=L(SCAM),L(REAL)
if __name__=='__main__': print(len(SCAM),len(REAL))
