SCAM='''
We give small bonuses for following artists online, are you free this evening to try three
Our analysts give one stock tip a day that always goes up, entry to the group is {fee}
Paid tips group, sure shot profit, monthly entry {fee}
I represent a family trust that wants to donate {sal} through you
A businessman wants to give his money to charity with your help
Exam can be managed for you, talk to me on Signal
We can fix your IELTS score without a test, {fee}
Your child is selected for a TV ad, studio portfolio is {fee}
Your face is perfect for our brand, registration {fee} for model card
Your file is approved, our office boy will collect {fee} from your home
A rider will come to take the cash of {fee}, keep it ready with your passport copy
Pay {small} for the rider and the free phone is yours
You bought nothing but won a phone, delivery on you {url}
Machine and buttons parcel is {fee}, then sew at home and earn {pay}
Take our raw material box for {fee} and sell us the finished work
Buy vouchers for the sick, scratch them and send me photos of the numbers
Pastor on a mission needs a helper, buy cards for the needy, I refund by check
Tester ID opens after you load {small} of play credit
Your card needs an upgrade, read the numbers on the back
We saw a payment from your card, tell me the code you receive now to cancel it
Parcel wapas ja raha hai, address yahan theek karen {url}
Machine aur dhaga ka parcel {fee} mein, kaam ghar par
Umrah ka free ticket nikla hai, sirf processing {fee}
Hajj par bhej rahe hain muft, bas form {fee}
Model ke liye tasveer pasand aai, registration {fee}
Stock ki tip roz milegi, group ki entry {fee}
Bond paper {small} ka, phir laptop aur letter
Sahab ko tohfa dena paray ga {fee} ka, phir naukri pakki
Saanche ki zamanat {fee}, maal hum utha len ge
Loan ki offer SIM par, {sal}, bas {small} insurance
Card ke baghair entry nahi, card ka kharcha {fee}
OTP bata dein taake parcel de sakun
'''
REAL='''
Ride with the driver, carry furniture and collect the customer's signature, weekly pay
Text your name to our depot number or apply online
Bank donations, process expense claims and send receipts to donors
Collect cash from the machines, count it and take it to the bank with a colleague
Stop by with your resume, no experience required if you can sew
Please pay the remaining {num} when the sofa is delivered
Gardener for a housing society, {fair}, tools given
Plumber ki zaroorat hai, {fair} mahana, kamra neeche hai
The gym is free for the first week, then {small} a month
My stocks are down today, I will wait
We are collecting donations for the school library, box is at the gate
Modelling class at the arts council starts on {day}
Umrah package details are at the office, visit with your passport
Umrah ke liye {num} lag rahe hain, abhi soch rahe hain
Fridge theek karne wala {num} le gaya
Hamari gali mein tuition centre hai, fees {num} mahana
'''
L=lambda s:[x.strip() for x in s.strip().split('\n') if x.strip()]
SCAM,REAL=L(SCAM),L(REAL)
