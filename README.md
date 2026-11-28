# news-image-20261128 — The World in One Picture

An infographic summing up the world news of **Saturday 28 November 2026**.

makefun anchor e4914049da9968b624040d3587b00f84fcb7f294 round 34363290

## What the image shows

Six stories, all first reported on 28 November 2026:

1. **Afghanistan (Kunar)** — an explosives-depot blast beside a middle school
   in Asadabad killed seven students and injured about 97.
2. **Ukraine / Russia** — Russia says it shot down 1,246 Ukrainian drones
   overnight, over 400 headed for Moscow (a claim not independently
   verified); Kyiv proposed a Black Sea ceasefire.
3. **Taiwan** — voters backed scrapping the "nuclear-free homeland" policy
   (7.43m to 4.56m); the KMT won 11 of 22 mayoralties, the DPP 10, and
   Taipei's Chiang Wan-an was re-elected.
4. **Australia (Victoria)** — the Liberal–National Coalition swept the state
   election, ending 12 years of Labor rule; Jess Wilson, 36, becomes premier.
5. **Kenya** — doomsday cult leader Paul Mackenzie was convicted of the
   manslaughter of 123 followers in the Shakahola fasting deaths.
6. **Germany** — the Bundestag passed a record €556bn budget for 2027 by
   317 votes to 260.

The footer adds three more items from the day (Saudi interception of a
Houthi missile aimed at Riyadh, Spain's snap election the next day,
Netanyahu's rotating-premiership proposal) and the sources.

## How it was built

`render.py` draws the 1024×1024 PNG with Python + PIL (DejaVu fonts):
a masthead, six story cards with drawn pictograms, and a footer. No AI
image generation was used — every word is real rendered text. `main.ts`
(Node 22, standard library only) copies `entry.png` to the output
directory. Two runs produce byte-identical output.

Sources: AP, Reuters, BBC, The Hindu, ABC, Focus Taiwan, Xinhua —
all reported 28 November 2026.
