# Glossary

## Current terms (concept draft 4)

- **Nexhibit**: the record, an open protocol for a tamper-evident record of what can be known about news claims, and of what can't. From N (news) and exhibit, one numbered piece of evidence (D78). Called "newscash" until then.
- **Beadstreet**: the sister project for play, a glass bead game on top of the record (D79, D80).
- **Glasperlenspiel**: Hesse's *The Glass Bead Game* (1943), the inspiration for Beadstreet, and a warning (Castalia).
- **Bead**: a typed unit from the record that Beadstreet plays with: an artifact, an evidence fact, a question, an assumption.
- **The clock**: the daily, Bitcoin-timestamped log of published fact-checks, the first running piece of the record's bottom layer (D73, D74).
- **Artifact**: a file (image, video, document), identified by its exact content hash (D42).
- **Event anchor**: a nameless event, "something at these coordinates, in this time window, first stamped at T" (D45).
- **Settling question**: the key of a claim, the question whose answer settles it, written in the tiny claim language (D43, D61).
- **Reading**: one meaning of an ambiguous claim. **Received reading**: how the audience understood it, used until the claimant says which reading they meant. **Context request**: the standing, dated question to the claimant (D51, D53).
- **Claim kind**: provable now, provable later, or matter of judgment (D38).
- **Evidence fact**: a mechanically checkable statement, such as "this file existed at this address by time T", paid when verified and new, whichever way it points (D65). It has one of four types: existed-by, matches, shows, not-found, and always points at a stamped file (D87).
- **Assumption**: a judgment step stated explicitly in a derivation. An angle is a set of assumptions (D47).
- **Evaluator**: a named, versioned method that computes a card's number from the shared evidence facts and assumptions, with a public track record (D66).
- **Card**: the face of a verdict: words, a number, one line stating the correct fact (or "Contested"), and "holds unless X" (D9, D10).
- **The four verbs**: look (free, private), give (evidence you hold, never paid), find (public evidence, paid per verified fact), ask (open a question, paid in) (D56, D64).
- **The rush**: the race to find evidence once a question opens (D21).
- **Usage map**: everywhere an artifact has been used, earliest first. **Question map**: all the questions of an event, asked or not (D40, D44).
- **The universal seven**: the standard questions opened for every event (D59).
- **Track record**: the one decaying measure of standing for agents, evaluators, resolvers and issuers (D56, D68).

## S0 vocabulary (2026-10-22, partly superseded)

Kept for the trail. Royalties, sponsors' stakes and single verifiers were replaced later (D23, D64, D65, D66).


- **Story**: a published piece (article, post, video) as a unit a reader encounters. It usually contains several claims.
- **Claim**: one checkable assertion inside a story ("X happened", "Y said Z", "this image shows W"). The likely unit of verification.
- **Event**: the real-world happening that many stories and claims refer to. A candidate key level above claims.
- **Key / identity**: how a story, claim or event is addressed in the store. Open question: exact hash, near-duplicate hash, embedding, canonical claim form, or event ID.
- **Verdict**: the stored answer for a key. It is not just true/false. It may carry which aspect, type of falsity, evidence, confidence, verifier, time and expiry.
- **Attestation**: a signed statement by a verifier about a key. It becomes the "verdict" a consumer sees once a trust policy is applied.
- **Verifier**: whoever produces an attestation (an AI pipeline, a fact-checking org, a community, an expert).
- **Sponsor**: whoever pays for a verification to be done.
- **Consumer**: a human (via feed or extension) or an agent (via a tool call) that reads verdicts.
- **Trust policy**: the consumer's choice of whose attestations count and how conflicts are resolved.
- **Lookup / hit / miss**: asking the store for a key's verdict. A hit returns one. A miss triggers (or invites) verification.
- **Cost of consuming**: the attention and psychological cost of reading a story or its debunking *before* knowing whether it is trustworthy. Pre-consumption lookup aims to avoid it.
- **Pre-consumption**: the lookup happens before the story is shown or ingested.
- **Cold start**: the period when no verdict exists yet, whether for a new story or a new network.
- **Royalty**: a payment flowing back to a sponsor (or first verifier) when others reuse a stored verdict.
- **Card**: the compact face of a verdict shown before the story: verdict words, a number, one line stating the correct fact, "holds unless X", and an evidence count (D9).
- **Holds unless X**: the required field naming the evidence that would overturn a verdict. It aims the gold rush and can trigger early expiry.
- **Checkpoint**: the moment a verdict's lifetime runs out, when a challenge round runs.
- **Challenge round**: at a checkpoint, a bounty to overturn the verdict. If unchallenged, the verdict is renewed and its finders and verifiers are paid (D12).
- **Contested**: the card state when verifiers who usually disagree have not agreed (D10).
- **Faded / historical**: an expired verdict nobody re-checked, shown with its date first (D11).
