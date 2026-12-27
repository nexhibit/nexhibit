# 14 The evidence language (O10, D77, D87)

**Question.** Which few types can hold the evidence real fact-checks use, so that a machine can store it and anyone can re-check it?

**Method (2026-12-27).** Six fact-checks from the clock's log, written out by hand: one recycled video, then five chosen to be awkward. Drafted by Claude, which proposed the types, picked the cases and judged the result, so this is a friendly test. Only the articles were read, not the posts and sources they link to.

## 1. The four evidence types (D87, provisional)

| Type | Meaning | Must also say |
|---|---|---|
| **existed-by** | This file existed by this time | The kind of time proof (ranked in D36) |
| **matches** | These two files are the same, except for this part | How they were compared, and which part differs |
| **shows** | This can be seen, read, heard or measured in this file, at this spot | With what: by eye or ear, an open tool, or a closed tool that has to be trusted |
| **not-found** | This is not in this collection | Which collection, as of when. "The internet" does not count |

**No file, no fact.** Evidence always points at a stamped file. A phone call counts once there is a recording or a signed statement; until then the record can only say "the article reports that he denied it".

Where, when, who, how it was made and what it means are **conclusions**, reached by the steps in section 3.

**What changed from the draft in D77** (existed-by, derived-from, located/dated, reading, states, said, not-found):
- *Located/dated*, *reading*, *states* and *said* are all cases of **shows**, plus a step.
- *Derived-from* became **matches**. A comparison proves that two files are the same except for one part, not which came first.

## 2. The six cases

| Case | Evidence | What it did to the types |
|---|---|---|
| [Recycled video](https://factly.in/unrelated-video-from-manchester-england-shared-as-canadian-police-arrest-man-who-waved-khalistani-flag-during-pm-modis-address-in-toronto/): an arrest "in Toronto" | existed-by (a copy, 18 November), matches, shows (police uniforms, shop signs), shows (news reports date the speech to 12 December) | *Located* fell apart into *shows* plus a conclusion |
| [Edited photo](https://srilanka.factcrescendo.com/english/monk-sofa-photo-man-replaced-altered/): one man swapped for another | existed-by (2021), matches except for one person | Broke *derived-from* |
| [False quote](https://srilanka.factcrescendo.com/english/prasanna-gunasena-elahera-sandbag-quote-false/): a deputy minister on sandbags | not-found, shows (the article reports a denial) | *Not-found* needs a named collection; the denial has no file |
| [AI image](https://srilanka.factcrescendo.com/english/punch-monkey-funeral-viral-images-videos-ai-generated-false/): a monkey's funeral | shows (a watermark, through a closed tool), shows (the zoo's notice: no farewell held yet) | *Shows* must name its instrument |
| [Statistic](https://www.factcheck.org/2026/12/in-touting-farm-bill-jeffries-exaggerates-how-many-were-on-the-verge-of-losing-snap/): 30 million "on the verge of losing" food aid | shows (enrolment figures, the list of states, the recorded statement) | Held; the dispute is about meaning |
| [Staged video](https://factly.in/this-video-of-a-woman-being-attacked-in-a-courtroom-is-behind-the-scenes-footage-from-a-shoot-it-does-not-show-a-real-incident/): a courtroom attack | shows (film lights), matches, shows (an earlier post calls it behind-the-scenes footage) | Held |

**The missing file.** Fact-check articles rarely give a fingerprint of the file they checked, so *matches* can't be re-checked from the article alone. The clock stamps the article's lead image, not the disputed file.

## 3. The steps (DRAFT, claude, not decided)

A **step** leads from evidence to a conclusion. One is mechanical. The other five are judgments, and each has a fixed "unless" that says how to attack it.

| Step | What it does | Holds unless | In how many of the 6 cases |
|---|---|---|---|
| **work out** | Compare dates, add numbers, apply logic: "older than the event, so it can't show the event" | (a machine can check it) | 4 |
| **trust** | Take the word of a person, document, platform or tool | the source is wrong or lying | 6 |
| **carry over** | What holds for one file holds for its match | the part that differs matters | 2 |
| **identify** | What is seen is this place, person, thing or technique | it only looks like it | 2 |
| **absence** | It would be there if it were true | it was missed, or was never recorded there | 2 |
| **read** | These words mean this | they meant something else (then split into readings, D51) | 1 |

**The cases as routes.** A route is a chain of steps to the answer.

- **Recycled video.** Time: trust (Facebook's date), trust (news reports), carry over, work out. Place: identify, work out.
- **Edited photo.** Trust (the forum's date), work out, absence (no earlier copy shows the other man).
- **False quote.** Absence. Second route: trust (the article's report of the denial, from the side that has an interest in it).
- **AI image.** Tool: trust (the watermark detector). Time: trust (the zoo's notice of 19 December), work out (the picture was already online on 13 December).
- **Statistic.** Trust (the official figures), work out (the affected states add up to 29.7 million), read. "Live in an affected state" holds; "about to lose the benefit" is not supported.
- **Staged video.** Look: identify (film lights). Word: carry over, trust (the uploader's description).

**What this shows.**
- **Trust is in every case.** Three routes do without anyone's word: the place in the recycled video, the lights in the staged one, and the missing quote, though *absence* is weak on its own. Finders should look for such a route first.
- **Two routes count as separate only if they share no file and no assumption** (in the spirit of D41 and D46).
- **A route is no stronger than its weakest step.** The card's "holds unless X" (D9) can be generated from it.

**Precedent.** Argumentation schemes (Walton) pair each common form of argument, such as expert opinion or argument from sign, with critical questions that attack it; his 1996 list has 26. The "unless" column borrows that form and keeps only what these cases used. Seen in search results only, the books not read: [overview](https://en.wikipedia.org/wiki/Argumentation_scheme). Also to study: a fact-check dataset that sorts evidence by its role ([arXiv 2601.07985](https://arxiv.org/abs/2601.07985)), UNVERIFIED.

## 4. Still open
- **A fair test.** The steps come from the same six cases, so they fit by construction. They need fresh, randomly drawn cases, best judged by someone else.
- How the steps are written down formally, and what the checker checks (D47).
- Whether *trust* should be split by kind of source (person, platform, issuer, tool), given how often it appears; issuers and tools already have track records (D49, D56).
- What each type costs to fake (D36).

## 5. A test on fresh cases (2026-12-27)

**Rules, fixed and published before any case was drawn.**
- **Draw:** all fact-checks in the clock's log up to today, without the six cases above, in an order shuffled with the hash of the commit that contains these rules as the seed. Take the first ten that can be opened and read. Skip a second article about the same claim. List every skip.
- **Task:** write down the evidence the article uses for its main verdict, and the steps from it to that verdict, using only the four types (section 1) and the six steps (section 3), unchanged.
- **Count, per case:**
  - *Type failure:* evidence that fits none of the four types.
  - *Step failure:* a move that fits none of the six steps.
  - *Blur:* two types or two steps fit equally well.
  - *No file:* evidence the article reports without any file behind it. This is not a failure of the language, but it is counted.
- **Reading the result:** the lists stay as they are if at least 8 of 10 cases have no type or step failure. A failure that appears in two or more cases calls for a change, whatever the total.
- **Limit:** the same AI that drafted the lists applies them. This tests coverage, not whether two people would write the same thing.
