# JobScan

Is a job real or a scam? Paste a job link, a job post or a message (English or Roman Urdu). Models trained for this project score the risk and show the words behind it. No outside AI service is used.

## Pages
- **Check a job**: link, job post or message, with a full report, copy and share buttons and recent checks
- **Check many**: a list or a CSV file, results saved as CSV
- **Red flags**: ten signs, a checklist and where to report
- **Quiz**: you against the model
- **How it works**: data, test results, a limit slider and a small model that trains live

## Put it online
1. **Website (GitHub Pages).** Upload all files to a repository, then Settings > Pages > Deploy from a branch > `main` > `/ (root)`. You can also open `index.html` on your computer, no installation needed.
2. **Backend (Render, optional).** On render.com choose New > Blueprint and pick the repository. It reads `render.yaml`. Copy the address you get into `js/config.js`:
   `window.JOBSCAN_BACKEND = 'https://jobscan-backend.onrender.com';`
   Without it, links are judged by their address and you paste the job text yourself.
   The free server sleeps when nobody uses it, so the first link can take about a minute.

Try the backend at home: `cd backend && pip install -r requirements.txt && python app.py`. Tests: `pip install pytest && python -m pytest backend`.

## The models
| Model | Method | Learned from |
|---|---|---|
| Word model | TF-IDF of words, word pairs and pieces of words + linear SVM | 84,291 messages and sentences |
| Neural network | word vectors + 320 filters of 1 to 5 words, 94,129 weights | the same |
| Advert model | TF-IDF of words and word pairs + linear SVM | 17,330 job posts (853 fake), 3,000 newer adverts |
| Link model | logistic regression on parts of the address | about 268,000 links |

The word model and the neural network vote together on messages. A job post is read as a whole and sentence by sentence, and the highest risk counts. The red flag list on the report is a set of plain rules. It explains, it does not change the score. For links, well-known sites are capped at 8% and short links or chat links get 50%, because their address says nothing.

## Test results
All tests use data the tested model had not seen.
| Test | Correct | Scams caught | Alarms that were right |
|---|---|---|---|
| Messages (5-fold, 20,265) | 97.9% | 94.8% | 96.2% |
| Links (new websites, 40,407) | 89.1% | 84.4% | 91.6% |
| Job posts (new companies, 17,330, limit 35%) | 96.7% | 44.4% | 79.8% |

- **Why only 44% on job posts?** Many projects split this dataset at random, so copies of one post land in both training and test. With a random split our model also reaches 98.9% correct and catches 80%. We keep all posts of a company on one side, which is harder and more honest. The sentence check then helps: in 500 real adverts with one scam line hidden inside, an early version found 75% when the kind of line was new to it. The final version finds 91%, but it has now seen those kinds of lines.
- **Last exam.** 48 new, difficult examples written before the final training and used once: 40 correct. 17 of 24 scams were caught, and 23 of 24 real ones passed.
- **False alarms.** 2% on 956 real Indeed adverts that were never used in training (we did use them to set the limits).

## Limits
- It judges words, not facts. It cannot know whether a company exists.
- Our own scam lines (about 1,500, varied by a program) may differ from what scammers write next.
- LinkedIn, Indeed and others often block page readers. Paste the text instead.

## Data
EMSCAD (University of the Aegean), UCI SMS Spam Collection, ExAIS SMS Spam, SpamHunter, NCSU SMS phishing data, Roman Urdu Dataset, Phishing.Database, PhishTank, Chrome UX Report top sites, public job adverts and job links from GitHub, GloVe vectors from the MIT licensed package wink-embeddings-sg-100d. The raw data is not in this repository. Check each licence before any commercial use. Fonts: Funnel Display and Funnel Sans (SIL Open Font License).

`training/` holds the Python code of every step. The paths inside point to the folder where the data was downloaded.
Order: `msg_data`, `cmp_msg`, `cmp_job`, `train_msg`, `train_cnn`, `train_job`, `train_url`, `export`, `export_cnn`, `export_sites`, `make_site_data`, then `final` and `alarm` for the tests.
