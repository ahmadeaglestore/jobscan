(function () {
'use strict';
const { esc, store } = UI, $ = id => document.getElementById(id);
const F = [
  ['You must pay first', 'Your seat is confirmed. Send 2,000 for the registration form, it is refundable.', 'An employer pays you. A form, an interview, training and an offer letter never cost money.'],
  ['Too much money for too little work', 'Like 20 videos a day and earn $200 from your phone.', 'The salary fits the job and the city, and it is paid once a month or every two weeks.'],
  ['Only on WhatsApp or Telegram', 'Our manager will interview you by chat. Add him on Telegram.', 'You speak to a person, by phone, by video or at the office, and get email from the company domain.'],
  ['Asks for codes, PIN or bank login', 'Send the 6 digit code you received so we can open your salary account.', 'HR needs only an account number, after you sign, and on an official form.'],
  ['Money passes through your account', 'Clients pay into your account, keep 10% and send us the rest.', 'A company uses its own bank account. If it needs yours, it is hiding stolen money.'],
  ['A cheque arrives before you start', 'Deposit this cheque and buy your laptop from our vendor.', 'The company buys the laptop itself. The cheque bounces days later and the bank wants the money from you.'],
  ['No interview, everyone is hired', 'No test, no experience, start today.', 'A real employer wants to know who you are, even for a simple job.'],
  ['Hurry, last seats', 'Only 3 seats left, pay before 5 pm.', 'You get time to think, to read the contract and to ask questions.'],
  ['A contact inside will arrange it', 'My uncle is in the department, give 50,000 and the post is yours.', 'Government posts are on official portals with a test and a merit list. Buying one is a crime.'],
  ['The address is almost right', 'Log in at linkedin-jobs-verify.com', 'The last part before the first slash is the real owner. linkedin.com is real, linkedin-jobs-verify.com is not.']];
$('flags').innerHTML = F.map(([t, a, b]) => `<article class="flag"><div class="say"><h3>${esc(t)}</h3><p>${esc(a)}</p></div><div class="say real" style="justify-content:center"><p>${esc(b)}</p></div></article>`).join('');
const L = ['I found the company website myself, not from the message', 'The same vacancy is on the official careers page', 'I called the number on the official website', 'I searched the company name together with the word "scam"', 'The sender writes from the company email domain', 'Nobody asked me for money, a code or a card number', 'I read the contract and know my salary, hours and address']; let on = store.get('list', []);
const count = () => { $('done').textContent = on.length === L.length ? 'All done. This is as safe as it gets.' : `${on.length} of ${L.length} done`; };
$('list').innerHTML = L.map((t, i) => `<label style="display:flex;gap:14px;align-items:flex-start;cursor:pointer;min-height:32px"><input class="tick" type="checkbox" data-i="${i}"${on.includes(i) ? ' checked' : ''}><span>${esc(t)}</span></label>`).join('');
$('list').onchange = e => { const i = +e.target.dataset.i; on = e.target.checked ? [...new Set([...on, i])] : on.filter(x => x !== i); store.set('list', on); count(); }; count();
})();
