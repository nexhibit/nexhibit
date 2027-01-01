# 14 The evidence language (O10, D77, D87)

**Question.** Which few types can hold the evidence real fact-checks use, so that a machine can store it and anyone can re-check it?

**Method (2026-12-27).** Six fact-checks from the clock's log, written out by hand: one recycled video, then five chosen to be awkward. Drafted by Claude, which proposed the types, picked the cases and judged the result, so this is a friendly test. Only the articles were read, not the posts and sources they link to.

## 1. The four evidence types (D87, provisional)

*D88 widened* not-found*; the current wording is in section 8.*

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

*This is the first list. It failed its first test. The current list is in section 8 (D88).*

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
- **Two routes count as separate only if they share no file other than the disputed one, and no assumption** (D90, in the spirit of D41 and D46). The disputed file is what the claim is about, so it can be in every route.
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

## 6. Result of the test (2026-12-27)

**The lists failed.** Counted strictly, 5 of 10 cases had no type or step failure; with a lenient reading of *not-found*, 7 of 10. The bar was 8.

The rules were published in commit 374a5c9, whose hash is the seed (`research/evidence/draw.py`, clock at 0a1d2f9, 482 fact-checks). One skip: number 2 of the draw, science.feedback.org, could not be opened. Only the articles were read. Six of the ten are not mainly about images or videos, unlike most of the first six.

| # | Case | Steps used | Failure |
|---|---|---|---|
| 1 | [A president's car surrounded "recently"](https://srilanka.factcrescendo.com/2026/12/21/president-anura-vehicle-protesters-april-2022-video-misleading/) (2022 footage) | trust, carry over, work out, absence | Type: open-web search |
| 3 | [Eight tankers taken off a sanctions list](https://factnameh.com/fa/fact-checks/2026-12-10-eight-iran-linked-vessels-sanctions-list) | trust, work out, identify, read | None. Blur: three ship names with one ID number, *identify* or *work out*? |
| 4 | [A police video with a false religious claim](https://factly.in/video-of-surat-police-parading-molestation-accused-is-shared-with-a-false-communal-claim/) | trust, carry over, work out | None |
| 5 | [A cancer drug offered for free](https://srilanka.factcrescendo.com/2026/12/02/free-caboz-cancer-medicine-donation-post-missing-context/) | identify, trust, work out, absence | Type: open-web search. Steps: applying a rule (unregistered drugs may not be sold); "what the post leaves out matters" |
| 6 | [An AI course at a Tehran university in 1973](https://factnameh.com/fa/fact-checks/2026-12-08-iran-ai-education-in-tehran-1973) (true) | trust | Step: "it fits what else is known about the time" |
| 7 | [A trial delay "will free" a former president](https://verafiles.org/articles/fact-check-duterte-will-not-be-freed-over-delayed-witness-presentation-in-icc) | (none sufficed) | Step: applying a rule (the court's statute) |
| 8 | [Two scientists in a "world's top 100 women" list](https://factnameh.com/fa/fact-checks/2026-12-23-iranian-women-scientists-ad-scientific-index-2027) | trust, read | None |
| 9 | [A bus app "to be extended" to trains](https://srilanka.factcrescendo.com/tamil/will-the-metro-bus-app-be-extended-to-railway-services-in-the-future/) | read, absence, trust | None |
| 10 | [Traffic lights "in Spain"](https://factnameh.com/fa/fact-checks/2026-11-30-iran-traffic-light-gaza-spain-france) (France, 2025) | identify, trust, carry over, work out, absence | Type: open-web search |
| 11 | [Doctors running with a heart](https://srilanka.factcrescendo.com/tamil/gampaha-heart-transplant-doctors-running-video-india-2024-false/) (India, 2024) | trust, carry over, work out, identify | None |

**No file:** in cases 4, 5 and 9 someone told the fact-checker something, with no document behind it.

**What failed**
1. **Open-web searches (3 cases).** "We searched and found nothing" is common, and section 1 excludes it. It never decided a case here.
2. **Applying a rule (2 cases).** A law, a statute or a medical guideline covers this case, so something follows. None of the six steps says that.
3. **"It fits" (1 case).** The claim agrees, or clashes, with what else is known. The false-quote case in section 2 has one too: irrigation isn't the deputy minister's portfolio. Section 3 should have listed it.
4. **"What's left out matters" (1 case).** This may not belong in the language: the question map (D44) already shows which questions a post leaves open.

**Repairs (proposed by claude, adopted provisionally as D88).** Still four types and six steps; three get wider.

| Now | Repaired | Holds unless |
|---|---|---|
| **not-found**: not in this collection | Not in this collection, **or not in this saved search** (engine, words, date, results page). It can be inspected, not repeated, so it stays weak | |
| **identify**: what is seen is this place, person, thing or technique | This is that: this place, person or thing, **or a case of this rule** | it only looks like it, or an exception applies |
| **absence**: it would be there if it were true | **expect**: if it were true, we would see this, or would not see that | there is another explanation |

The repairs are made to fit these ten cases, so they prove nothing yet. The next ten in the same draw order would be a fair second test.

## 7. Compared with formal verification languages (2026-12-27)

Prompted by a list from the author: Dafny, SPARK, TLA+, Lean 4 and Rocq, JML and CVL, SMT-LIB. From general knowledge, except where a source is linked.

**The basic difference.** They prove that a program or model meets its specification, and a proof stays proved. Evidence about the world is different: most steps rest on trust or recognition, and new evidence can overturn a conclusion. Here, only *work out* is of their kind.

| Language | What it does | Counterpart here |
|---|---|---|
| **SMT-LIB** (Z3) | Standard format for solvers that check whether statements can all be true | The step *work out*. Also a model for the record: one format, many evaluators (D66) |
| **Lean 4, Rocq** | A proof can come from anyone; a small core checks it. Lean's [`#print axioms`](https://lean-lang.org/doc/reference/latest/Axioms/) lists every assumption a proof rests on | Agents find, a small checker checks (D47, D56). "Holds unless X" is the same kind of list |
| **Dafny, SPARK** | Contracts: what a piece of code needs, and what it then guarantees | Each step: what it needs, what follows, and an explicit "unless" |
| **JML, CVL** | Specifications added to code that already exists | Evidence added to articles that already exist |
| **TLA+** | Finds errors in the design of distributed systems | Not the evidence language, but the protocol: log, stamps, commit-then-reveal |

**A trial with Z3.** The recycled-video case, written out by hand for the solver (`research/evidence/manchester_z3.py`). Asked for every smallest set of assumptions that defeats the claim, it returned the two routes of section 3: (1) the street is in Manchester; (2) Facebook's date, the news date and "same recording" together. So the machine can generate "holds unless" once the steps are typed. It can't tell whether an assumption is true, and the translation into its language was done by hand.

**What the list leaves out.** Languages for rules with exceptions are closer to this problem. [Catala](https://arxiv.org/abs/2103.03198), made for laws, is built on default logic: a rule holds unless an exception applies. That is the form of all five judgment steps. To study next (seen in search results only).

**Taken from this:** use an existing solver for *work out* rather than write one; generate "holds unless" by machine; consider TLA+ for the protocol later. **Not taken:** the word "verified" (section 5.3 of the concept: never call it formally verified news).

## 8. The lists as repaired (D88, provisional)

*D89 replaced the step* trust*; the current steps are in section 11.*

**Evidence types.** No file, no fact.
- **existed-by**: this file existed by this time (and the kind of time proof).
- **matches**: these two files are the same, except for this part.
- **shows**: this can be seen, read, heard or measured in this file, at this spot (and with what).
- **not-found**: this is not in this named collection, as of this date, or not in this **saved search** (engine, words, date, results page). A saved search can be inspected, not repeated, so it is weak.

**Steps.**

| Step | What it does | Holds unless |
|---|---|---|
| **work out** | Compare dates, add numbers, apply logic | (a machine can check it) |
| **trust** | Take the word of a person, document, platform or tool | the source is wrong or lying |
| **carry over** | What holds for one file holds for its match | the part that differs matters |
| **identify** | This is that: this place, person, thing or technique, or a case of this rule | it only looks like it, or an exception applies |
| **expect** | If it were true, we would see this, or would not see that | there is another explanation |
| **read** | These words mean this | they meant something else (then split into readings, D51) |

## 9. The second test (2026-12-27)

**Rules, fixed and published before the articles were read.** Same draw order, task, counts and bar as in section 5, with the lists of section 8, unchanged. The cases are the next ten in that order that can be opened, after leaving out a second article about the same claim: **numbers 12, 14, 15, 16, 17, 20, 21, 23, 27 and 28.** Skipped: 13, 18, 22, 24, 25 and 26 (sites could not be opened) and 19 (same claim as 17).
- **Already seen:** the address, claim and rating of each case, when the draw was listed; not the articles.
- **Open-web searches** count as *not-found* only if the article names the engine or the words, or the outlets searched. Otherwise they are counted as *no file*, not as a type failure.
- **"What the post leaves out matters"** is left to the question map (D44). It is counted separately, and the result is given with and without it as a failure.
- **If the lists fail again** (fewer than 8 of 10), no more patching: the steps get rethought.

## 10. Result of the second test (2026-12-27)

**The lists held, narrowly.** 9 of 10 cases had no type or step failure; 8 of 10 if "what the post leaves out matters" counts as a failure. The bar was 8. Rules published in commit 821be6d, before the articles were read.

| # | Case | Steps used | Failure, or close call |
|---|---|---|---|
| 12 | [State land leased "below its value"](https://srilanka.factcrescendo.com/2026/12/22/otters-club-land-prime-lands-lease-valuation-planning-missing-context/) | trust, work out, read, identify | None. Left out: the process began under earlier governments. Close call: may these two prices be compared at all? |
| 14 | [A fake quote card: "doctors from India"](https://srilanka.factcrescendo.com/english/health-minister-nalinda-india-doctors-strike-siyatha-card-false/) | expect, trust | None |
| 15 | [An AI video of a secret meeting](https://factly.in/video-of-bla-chief-brahamdagh-bugti-meeting-the-indian-ambassador-in-switzerland-is-ai-manipulated/) | identify, trust | None |
| 16 | [A quiz show with a swapped question](https://factly.in/an-edited-kbc-video-is-being-falsely-shared-as-amitabh-bachchan-asking-a-political-question-about-punjabs-anti-drug-efforts/) | trust, work out, expect | None |
| 17 | [A dam "cracked", so its gates were opened](https://srilanka.factcrescendo.com/english/victoria-dam-crack-spill-gates-ai-video-false/) | identify, trust, work out, expect | None. Close call: no step is called *cause*. It is built from a rule (the gates open by themselves above 438 m), the measured level and the dates |
| 20 | [A clipped speech, blamed on the wrong party](https://factly.in/clipped-video-of-hindu-mahasabha-leader-mocking-politicians-falsely-shared-as-a-bjp-rss-leaders-remarks/) | identify, trust, carry over, read | None |
| 21 | [A man filming in the year 2055](https://factnameh.com/fa/fact-checks/2026-11-23-white-mask-2055-time-travel-fictional-video) | trust, identify | None. Blur: is the clip part of the film project by *identify* or by *carry over*? |
| 23 | [A new WhatsApp rule "for the whole world"](https://srilanka.factcrescendo.com/2026/12/08/whatsapp-sim-binding-sri-lanka-india-only-misleading/) | identify, trust, expect | None |
| 27 | [Fake cards with a party's excuse](https://srilanka.factcrescendo.com/english/namal-airbus-age-25-slpp-quote-card-false/) | expect, identify, work out, trust | None |
| 28 | [An electric comb that "cures baldness"](https://factnameh.com/fa/fact-checks/2026-12-07-electric-comb-hair-regrowth-mice-study) | trust, read | **Step:** from mice to people |

**How firm is this?** Not very. The same AI wrote the lists, applied them and judged the close calls. Someone stricter could count *cause* (17) and the price comparison (12) as failures as well; that would leave 7 of 10, below the bar.

**The one failure.** Whether a result in mice holds for people fits no step. *Carry over* has the right "unless" (the part that differs matters), but speaks only of files. By the rules, one case is not enough for a change. Noted as a candidate: widen *carry over* to samples and models. *Adopted later by the author's choice (D92, section 11).*

**What the 26 cases show together** (the first six, then two tests of ten)
- **Trust is used in 25 of 26.** The list treats all trust alike, but a platform's date, a detector's score, a ministry's statement and a denial by the person concerned are very different. This is the weakest part of the language.
- **Interviews leave no file.** In 7 of the 20 test cases (4, 5, 9, 12, 14, 17, 27) the fact-checkers asked someone and report the answer without a document. A signed, stamped statement would close that gap.
- **All 20 test cases fit the four evidence types**, once a saved search counts.

## 11. Without trust (D89, provisional)

**The author's objection:** trust in people and organizations is the main problem in news anyway, so can the language do without it?

**Not completely, but no step may rest on it.** News is about things the reader didn't see, and a timestamp proves that a file existed, not that its content is true. What can go is having to believe one particular source.

**The rules**
- *Trust* is no longer a step. "X says so" is evidence of the type *shows*: it proves that X said it, never that it is so.
- A new step takes its place, **corroborate**: separate sources show the same thing. Holds unless they copied each other, or share an interest.
- **When two sources count as one (D91).** For a given claim, if one copied the other (a mirror, translation or excerpt), or if they share an interest in it. The link is made for that claim only. The record shows who made it and why, and a later entry can withdraw it.
- **Where the word makes it so** (a law, a sanctions list, a ranking, a ruling), the document is the fact. Only its being genuine is needed.
- **Where only one source says it, the record says exactly that:** "only X says this". The question stays open.
- ***Carry over* is wider (D92).** What holds for one holds for its match, or for others like it. Holds unless the difference matters, or too few were checked. So it also covers going from mice to people, or from a few cases to all.

**The six steps now:** work out, corroborate, carry over, identify, expect, read.

**The price.** More questions stay open, above all in the first hours and about things only insiders know. And "trust nobody" also helps liars, so the record must show just as clearly when something is well confirmed.

**Rules for the recheck of all 26 cases, published before it was done**
- **Question:** is there a route to the article's main finding in which nothing rests on a single source's word?
- **Outcomes:** *answered*; *answered, weakly* (the only such route is "nothing was found where it should be"); *only X says so*.
- A **date shown by a platform** is that platform's word. It counts as corroborated only if a separate organization dates the thing too.
- A link in the article counts as a public file that shows what the article says it shows. Something the fact-checker was only told does not count.
- **Limit:** done by the same AI, from the articles alone. My guess beforehand was "roughly 20 of 26".

## 12. Result of the recheck without trust (2026-12-27)

**20 of 26 cases still reach their main finding without resting on a single source's word.** Two reach it only weakly, and four end at "only X says so". The rules were published in commit f5e0b12. The first six cases are A1–A6, in the order of section 2; the others keep their draw numbers.

| Outcome | Cases | How |
|---|---|---|
| **Answered: anyone can look** (11) | A1, A5, A6, 9, 10, 15, 17, 20, 21, 27, 28 | It is visible or recorded: police uniforms and shop signs, film lights, a full speech, a parliament recording, a cup whose handle comes and goes |
| **Answered: the word makes it so** (5) | 3, 5, 7, 8, 23 | A sanctions list, a register of medicines, a court's statute, a ranking, a government order |
| **Answered: corroborated** (4) | A2, A4, 1, 11 | Two platforms, or a platform and a broadcaster or parliament, date the same thing; two separate detectors agree |
| **Answered, weakly** (2) | A3, 14 | Both are false quotes: nothing was found where it should be, and beyond that there is only the denial |
| **Only X says so** (4) | 4, 6, 12, 16 | See below |

**The four that end at one source**
- **4, who was arrested:** the police report, the news reports and the answer to the fact-checker all go back to the **police**. Many reports, one source.
- **6, the 1973 AI course:** the document is genuine because **one unnamed professor**, quoted by a student newspaper, says so. That it fits the time doesn't prove it.
- **12, the state land:** the authority, the ministry and the company all took part in the deal, so they **share an interest**. Key documents are confidential.
- **16, the quiz show:** the comparison proves that one version was altered. Which one rests on **YouTube's date** alone. A second dated copy would settle it.

**Answered, but with a part that rests on one source**
- **17, the dam:** anyone can see that the video doesn't show this dam. That no crack caused the gates to open, **only the dam's operator says**.
- **A5:** the number of people receiving food aid comes only from the agency. The dispute about its meaning doesn't depend on it.
- **28:** the result in mice comes only from its authors. That nothing is shown for people can be read in the paper itself.

**What this teaches**
- **Losing *trust* cost little, and what it cost is informative.** The four cases are the ones where a reader should be told "only X says this".
- **Counting sources is not enough.** Case 4 has many reports and one origin; case 12 has three parties and one interest. *Corroborate* needs both checks: copied? same interest?
- **What has to be separate is the record, not the content.** In A2 the second post may well be a copy, but two organizations dated it independently.
- **Independent stamps replace a platform's word.** Case 16 fails only for lack of a second date. Stamping media early (D36, the clock) closes exactly this gap.
- **False quotes are the hard case.** You can't prove that nobody said something. A public place where people sign what they did say would help more than any search.

**How firm is this?** The result equals the guess I published beforehand, made by the same judge, so it confirms little. The links in the articles were not opened. Another judge might move cases 5, 16, 17 and 21.
