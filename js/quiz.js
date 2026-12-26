(function () {
'use strict';
const { esc, pct, store } = UI, box = document.getElementById('quiz');
/* 1 = scam. Written for this quiz. */
const Q = [
  [1, 'Your parcel worker job is approved. Boxes come to your home, you change the label and post them again. $60 for each box, no interview.', 'This is reshipping. The boxes hold goods bought with stolen cards.'],
  [0, 'Hi Bilal, your interview is on Thursday at 2 pm in our Karachi office. Please bring your degree and one reference.', 'A date, a place and normal documents. Nothing to pay.'],
  [1, 'We paid 312 members yesterday! Follow pages, take screenshots, get Rs 150 each. First recharge Rs 1,000 to open your account.', 'A task scam. Small payouts come first, then your deposit is gone.'],
  [0, 'Hiring riders in Multan. Own bike and licence needed. Visit our office with a copy of your CNIC. Registration is free.', 'It asks for a visit and says it is free.'],
  [1, 'Dear applicant, the bank needs the code you received to open your salary account. Reply with the code now.', 'The code lets them into your account. Nobody should ask for it.'],
  [0, 'Your code is 481 220. It expires in 10 minutes. Never share it with anyone.', 'A normal login code. It tells you not to share it.'],
  [1, 'Bhai Oman ka visa ready hai, interview nahi hoga. Bas 40 hazar advance de do, baqi pohanch kar.', 'Advance money and no interview are two red flags.'],
  [0, 'Hamen school ke liye teacher chahiye. Tankhwa 45 hazar. Demo class Monday ko hai, CV sath layen.', 'A demo class and a normal salary.'],
  [1, 'You are hired as remote assistant! We will mail a cheque. Deposit it, buy a laptop from our vendor and keep $100.', 'The cheque will bounce and you lose what you sent.'],
  [0, 'Warehouse worker, no experience needed, paid training from day one. $19 an hour, weekly direct deposit. Background check paid by us.', 'No experience is fine when the training is paid and the pay is normal.'],
  [1, 'Police constable seats available. The test is already managed. 3 lakh, one part now. Do not tell anyone.', 'Secret deals for government posts are fraud.'],
  [0, 'Please never pay anyone for a job in our company. All vacancies are on our careers page.', 'It talks about fees, but as a warning.'],
  [1, 'My trading group made 40% this week. Put in $200 today and I will send you $600 on Friday.', 'Guaranteed profit does not exist.'],
  [0, 'We need a content writer for two posts a week. 4 cents per word, paid every Friday. Please send two samples.', 'Fair pay for real work, and nothing to pay.'],
  [1, 'Congratulations, your number won 5 lakh in the lucky draw. Send 3,500 for tax to receive the prize.', 'You cannot win a draw you did not enter.'],
  [0, 'Ammi ko 5 hazar bhej diye hain, un se pooch lena.', 'Just family talk about money.'],
  [1, 'Your Indeed profile is blocked. Log in at indeed-profile-verify.top to keep your applications.', 'The real address is indeed.com.'],
  [0, 'We are sorry, the position has been filled. We will keep your CV for six months.', 'A polite no is a sign of a real company.'],
  [1, 'Hi mum, my phone is broken, this is my new number. Can you send 15,000 quickly? I will explain later.', 'Call the old number first.'],
  [0, 'Can you cover my shift tomorrow? I have a doctor appointment at 11.', 'A normal message from a colleague.']];
let set, i, you, bot, log;
function start() { const pick = y => Q.filter(q => q[0] === y).sort(() => Math.random() - .5).slice(0, 5); set = pick(1).concat(pick(0)).sort(() => Math.random() - .5); i = you = bot = 0; log = []; ask(); }
const dots = () => `<div class="dots" role="img" aria-label="Question ${Math.min(i + 1, 10)} of 10">${set.map((_, k) => `<i class="${log[k] === undefined ? '' : log[k] ? 'y' : 'w'}"></i>`).join('')}</div>`;
function ask() { box.innerHTML = `${dots()}<div class="paper bubble" style="max-width:none">${esc(set[i][1])}</div><div class="answers"><button class="btn bad" data-a="1">Scam</button><button class="btn" data-a="0">Real</button></div>`; box.querySelectorAll('[data-a]').forEach(b => b.onclick = () => answer(+b.dataset.a)); }
function answer(a) {
  const [y, t, why] = set[i], p = JobScan.checkText(t).p, ok = a === y, m = (p >= .5 ? 1 : 0) === y; log[i] = ok; you += ok; bot += m;
  box.innerHTML = `${dots()}<div class="paper bubble" style="max-width:none">${esc(t)}</div><div class="flag"><div class="say${ok ? ' real' : ''}"><h3>${ok ? 'Correct' : 'Not this time'}, it is ${y ? 'a scam' : 'real'}</h3><p>${esc(why)}</p></div><div><h3>The model says ${pct(p)}% risk</h3><p>${m ? 'It was right.' : 'It was wrong on this one.'}</p></div></div><button class="btn big" id="next">${i < 9 ? 'Next message' : 'See the result'}</button>`;
  const n = document.getElementById('next'); n.focus(); n.onclick = () => { if (++i < 10) { ask(); box.querySelector('[data-a]').focus(); } else end(); };
}
function end() { const best = Math.max(you, store.get('best', 0)); store.set('best', best);
  box.innerHTML = `${dots()}<div class="sq"><div class="${you >= bot ? 'isgood' : 'isbad'}"><b>${you} of 10</b>You</div><div class="isgood"><b>${bot} of 10</b>The model</div></div><h2>${you > bot ? 'You beat the model' : you === bot ? 'A draw with the model' : 'The model was better this time'}</h2><p class="soft">Your best result on this device: ${best} of 10.</p><div class="row"><button class="btn" id="re">Play again</button><a class="btn ghost" href="learn.html">Learn the red flags</a></div>`; document.getElementById('re').onclick = start; }
start();
})();
