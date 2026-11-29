# news-image-20261128 — The World in One Picture (v2)

An infographic summing up the world news of **Saturday 28 November 2026**,
rebuilt from the complete day's reporting (v1 was built mid-day).

makefun anchor e4914049da9968b624040d3587b00f84fcb7f294 round 34363290

## What the image shows

Six stories, all first reported on 28 November 2026:

1. **Afghanistan (Kunar)** — an explosives-depot blast beside a middle school
   in Asadabad killed at least 10 students and injured 100+; officials
   blame negligence. (v1: toll was 7 killed, ~97 hurt at the time.)
2. **Ukraine / Russia** — Russia says it downed 1,246 Ukrainian drones
   overnight, 400+ bound for Moscow (a claim not independently verified);
   Kyiv proposed a Black Sea ceasefire and Zelenskyy offered a front-line
   freeze. (v1: ceasefire only; Zelenskyy offer added.)
3. **Taiwan** — voters backed scrapping the "nuclear-free homeland" policy
   (7.20m to 4.43m); the DPP won 9 of 22 mayoralties, its best local result
   in a decade, and the KMT held Taipei (Chiang Wan-an re-elected, 53.8%).
   (v1: seat split was wrong — it said KMT 11, DPP 10.)
4. **Australia (Victoria)** — the Liberal–National Coalition won at least
   49 of 88 seats, ending 12 years of Labor rule; Jess Wilson, 36, becomes
   premier; Ben Carroll conceded and lost his seat. (v1: no seat count,
   no Carroll detail.)
5. **The Gulf (new)** — Saudi Arabia intercepted a Houthi missile aimed at
   Riyadh; the US disabled the Pacific Archer for breaching its Iran
   blockade; Iran's Guard claims two tankers hit mines (unverified).
   (Replaces Kenya as a main story.)
6. **Myanmar (new)** — a military airstrike on a school and monastery in
   Magway, first reported Saturday, killed at least 30 including an infant
   and children, opposition says; the toll is unverified.
   (Replaces Germany as a main story.)

The footer keeps the two demoted v1 stories (Kenya — Mackenzie convicted
of 123 manslaughter counts; Germany — record €556bn budget) plus three
more items from the day (14 migrants found dead off the Canary Islands,
Netanyahu's rotating-premiership offer, Spain voting on Sunday) and the
sources.

## How it was built

`render.py` (rewritten for v2) draws the 1024×1024 PNG with Python + PIL
(DejaVu fonts): a masthead, six story cards with drawn pictograms, and a
footer. No AI image generation was used — every word is real rendered
text. `main.ts` (rewritten for v2; Node 22, standard library only)
copies `entry.png` to the output directory. Two runs produce
byte-identical output.

Sources: AP, Reuters, BBC, AFP, ABC, Focus Taiwan, Dawn, The Hindu —
all reported 28 November 2026.
