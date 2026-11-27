# Report — The World in One Day, Thursday 26 November 2026

Entry for make.fun competition `news-image-20261126`: one 1024x1024
front-page image summing up the world news of Thursday 26 November
2026. All headlines and blurbs are original wording of the facts
below; no text was copied from any source.

## The six stories

### 1. Lead — Two Italians killed in drone strike on Kuwait; Iran blamed, Iran denies
Two Italian technicians working for Rheinmetall Italia were killed
on 26 November when drones struck an air-defence surveillance
station in Kuwait where they worked. Italy's Foreign Minister
Antonio Tajani told the Senate in Rome; Kuwait's Defence Ministry
confirmed the deaths. Two others were injured: a Pakistani national
and a Kuwaiti army captain. Italy and Kuwait blame Iran; Iran
denies it — Foreign Minister Abbas Araghchi called the attack
suspicious and offered a joint investigation, and armed forces
spokesman Abolfazl Shekarchi raised a possible false flag by the
US and Israel. It was the second reported Iranian attack on Kuwait
this month. The image frames the attribution as contested, not
settled. Sources: Reuters (via DailyFoxNews), BBC, Times of
Israel / Algemeiner.

### 2. Houthis hit Saudi Jizan refinery, one Nepali worker killed
Yemen's Houthis intensified attacks on Saudi Arabia on 26 November:
a projectile struck Jizan Port/refinery on the Red Sea coast,
killing a Nepali worker and injuring several. The Saudi-led
coalition intercepted a drone near Jeddah and missiles over Riyadh
and blamed the Houthis. Houthi claims of strikes on Ras Tanura and
Riyadh's financial district are unverified and are not shown as
fact. Sources: webindia123 (SRN), The Daily Jagran, sembr.live
Hormuz tracker.

### 3. Russia's overnight strikes hit Kyiv and seven regions
Overnight 25–26 November, Russia fired ballistic missiles and 113
attack drones at Kyiv and seven Ukrainian regions: two killed in
Kharkiv, seven wounded in Kyiv's Desnianskyi district, a shopping
centre hit, power cut in seven regions. On 26 November President
Zelenskyy said Russia was nearing the end of preparations for a
new large-scale attack and urged people to heed missile alerts.
Ukraine's General Staff put Russian personnel losses at 55,629 in
the first 25 days of November, a new monthly record. Ukraine also
struck Transneft's Subkhankulovo oil pumping station in
Bashkortostan. Sources: h.ua / ISW, Meanwhile in Ukraine, IC Brief.

### 4. Asian markets rebound; Bank of Korea hikes to 3.25%
On Thursday 26 November Asian stocks rebounded from Wednesday's
rout, led by chipmakers: Taiex up about 3%, Kospi up about 1.7–1.9%,
Nikkei up about 1.5–1.9%, Hang Seng up about 1.9%, SoftBank up 11%,
SK Hynix up about 3.5–4%, Samsung up about 2%. The Bank of Korea
raised its base rate 25bp to 3.25%, a two-year high and its third
hike since July. US markets were closed for Thanksgiving. Sources:
Morningstar / Dow Jones, InvestingLive, CoinEdition, CNBC TV18.

### 5. EU leaders pick Pablo Hernández de Cos as next ECB president
Eurozone leaders at a Brussels summit on 26 November chose Spain's
former central bank governor Pablo Hernández de Cos, now general
manager of the Bank for International Settlements, to succeed
Christine Lagarde as European Central Bank president — the first
Spaniard to hold the post. Lagarde steps down early on 7 February
2027; formal appointment is expected at the December summit.
Sources: AP (via LaPost / DailyFoxNews), Reuters (via KWSN /
Global Banking & Finance), Al Jazeera.

### 6. Israeli strikes kill at least nine in Gaza
Overnight and on Thursday 26 November, Israeli airstrikes and
gunfire killed at least nine Palestinians in Gaza (Reuters counted
nine; AP's later count was ten, so the image says "at least nine"),
a third consecutive night of air attacks despite a year-old
ceasefire. A strike on a residential apartment in Deir al-Balah
killed Hamas-appointed deputy education minister Khaled Abu Nada
and his wife; other strikes in Gaza City and Deir al-Balah killed
seven more, and one man was killed near the yellow line. Sources:
Reuters (via SRN / WTBX), AP (via WDIV / LaPresse), Al Jazeera.

## Exclusions

- Hormuz tanker mine claims — a rolling story already used as a
  previous edition's lead; excluded to avoid repeating it.
- Cairo tanker crash follow-up — a follow-up to a previous day's
  story, not news of 26 November itself.
- US tariff proposals — announced on 25 November; used only as
  context inside the markets story.
- Dow 50,000 close — an earlier day's close; context only.
- Ebola in DR Congo, Guinea-Bissau election postponement, and
  North Korea nuclear remarks — only single-sourced in the
  research; not used.
- Macy's Thanksgiving Day Parade postponement — only a weak single
  source; not used.
- Bangkok Bangchak refinery explosion — well-sourced and dated
  26 November, but held as an alternate only; the entry keeps
  exactly six stories.

## How it is built

`draw.py` (Python, Pillow) renders the front page deterministically
to `entry.png` (1024x1024 PNG). `main.ts` (Node, standard library
only) copies `entry.png` to the output directory.
