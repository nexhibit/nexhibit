# Systems for verifying that digital objects are authentic, unaltered, and existed at a given time (state as of Nov 2026)

Method note (read first). Compiled 2026-11-22. The sandbox firewall blocked every direct page fetch: WebFetch returned HTTP 403 and curl got "Approval required for eprint.iacr.org" and similar for other hosts. **So every finding below comes from web-search result summaries, not from reading the full pages.** Each citation gives the URL of the page the search surfaced. Dates are the publication dates the search reported, where it reported one. Items tagged "(standard reference, not fetched)" are long-stable facts from well-known primary documents, such as RFC numbers. They are cited to the canonical URL but were not re-read this session. Anything tagged UNVERIFIED could not be confirmed from a primary source. To upgrade these notes, approve the pending fetches (`sbx policy approval ls`) and re-read the primary pages. The most valuable re-reads are eprint.iacr.org/2026/804, arxiv.org/abs/2604.24890, blog.google (the Pixel C2PA post) and spec.c2pa.org.

Framing for newscash. Every system below proves one of four narrow things. (a) **Key possession**: someone holding key K signed these bytes. (b) **Integrity**: the bytes have not changed since signing or hashing. (c) **Existence no later than T**: this hash existed by time T. (d) **Membership in an append-only log**: this entry is in the log, and the log has not been rewritten. None of them proves that the depicted event happened or that a claim is true. "Older material weighs most" needs (c) from a party independent of the material's author. "Earliest copy needs an independent archive timestamp" needs (c) plus (b) from a third party: an archive or a timestamp authority, ideally anchored somewhere publicly checkable.

## 1. Digital signatures and PKI (X.509, CAs, revocation, eIDAS qualified signatures and seals)

### Takeaway
A signature proves only that the bytes were signed with a private key, and that the key chains to a CA someone chose to trust. It does not prove the content is true, and it does not prove *when* the signing happened. Signing time is self-asserted unless a third-party timestamp is attached. The weak points in practice are CA misbehaviour, leaked keys, and revocation that relying parties often fail to check. The Web PKI is answering these by enforcing Certificate Transparency (CT) and shortening certificate lifetimes toward 47 days, and by abandoning OCSP. eIDAS adds a legal layer: qualified certificates, QSCD hardware and EU Trusted Lists. That layer raises legal presumptions but still rests on trust in operators.

### Cited Findings
- **What a signature proves.** The X.509 and CMS model binds a public key to a subject through a CA-signed certificate. Verifying a signature shows that the holder of the matching private key signed the exact bytes. It says nothing about whether the content is accurate. The signing-time attribute is asserted by the signer — [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280) and [RFC 5652](https://www.rfc-editor.org/rfc/rfc5652) (standard reference, not fetched).
- **Revocation is fragile.** Verification needs to establish that the signing key had not been compromised as of the time of verification. An RFC 3161 token's validity also depends on the TSA's certificate chain staying available and trusted — [Wikipedia: Trusted timestamping](https://en.wikipedia.org/wiki/Trusted_timestamping) (secondary; date not shown).
- **Let's Encrypt switched off OCSP on 6 Aug 2025** (reported in a 2026 PKI statistics page) — [nhimg.org Certificate Outage and PKI Statistics 2026](https://nhimg.org/certificate-outage-and-pki-statistics-guide) (secondary).
- **CA failure case: Entrust (2024).**
  - Chrome stopped trusting new Entrust TLS certificates whose earliest SCT came after 11 Nov 2024, enforced from Chrome 131. One Chromium update gives 12 Nov as the effective date.
  - Chrome cited years of compliance failures and unmet improvement commitments. Entrust had admitted mis-issuing more than 26,000 EV certificates.
  - Apple followed on 15 Nov 2024 and Mozilla on 30 Nov 2024. Entrust sold its public certificate business to Sectigo in 2025.
  - Sources: [Chromium quarterly updates](https://www.chromium.org/Home/chromium-security/quarterly-updates/); [DigiCert blog](https://www.digicert.com/blog/key-takeaways-from-the-entrust-incident); [InfoWorld](https://www.infoworld.com/article/3594602/what-entrust-certificate-distrust-means-for-developers.html); [Encryption Consulting](https://www.encryptionconsulting.com/firefoxs-mozilla-follows-google-in-distrusting-entrusts-tls-certificates/).
- **The distrust was graded using CT timestamps.** Certificates logged to CT before the cutoff stayed trusted until expiry. One commenter objected that SCT timestamps were "never intended to be used as a timestamping system like this." This is a real precedent: a log timestamp was used to decide trust after the fact — [Hacker News thread on Entrust distrust](https://news.ycombinator.com/item?id=40812833) (forum; opinion).
- **Shorter lifetimes (CA/B Forum Ballot SC-081v3).** Maximum TLS validity falls to 200 days by March 2026, 100 days by March 2027 and 47 days by March 2029. The ballot covers only publicly trusted TLS, not private PKI or document-signing certificates — [Encryption Consulting](https://www.encryptionconsulting.com/the-implications-of-googles-move-against-entrust-and-what-it-means-for-you/) (secondary).
- **eIDAS basics.**
  - A qualified electronic signature or seal needs a qualified certificate from a Qualified Trust Service Provider (QTSP) on a national Trusted List, and a qualified signature/seal creation device (QSCD). National lists are aggregated in the EU List of Trusted Lists (LOTL).
  - The EU publishes QSCD notifications, with entries dated 2026 (for example "SRC.00076.QSCD.02.2026 – LuxTrust Crypto Box device V2").
  - Sources: [EU eIDAS QSCD notification list](https://eidas.ec.europa.eu/efda/browse/notification/qscd-sscd); [walt.id EU Trust Lists](https://docs.walt.id/concepts/trust-systems/eu-trust-lists).
- **eIDAS 2.0 (Regulation (EU) 2024/1183)** adds new qualified trust services: qualified electronic archiving, qualified electronic ledgers, qualified electronic attestations of attributes, and remote management of QSCDs — [Wikipedia: Regulation (EU) 2024/1183](https://en.wikipedia.org/wiki/Regulation_(EU)_2024/1183); [qtsa.eu on qualified archiving](https://qtsa.eu/qualified-electronic-archiving-timestamps/) (vendor).
- **Conflicting 2026 deadlines (UNVERIFIED).**
  - One vendor says Trust List format v6 is enforced from 28 Apr 2026 under Implementing Decision (EU) 2025/2164 — [certyneo](https://certyneo.com/en/blog/eidas-2-nouveau-reglement-2026).
  - Another says remote seal and signature devices had to align by 21 May 2026 — [truescreen.io](https://truescreen.io/articles/eidas-2-21-may-2026-deadline-remote-digital-seals/).
  - Sources also disagree on the acronym and article for qualified archiving. Check against the Official Journal.

### Inferences
- For newscash, a signature on a news item is evidence of origin. It shows the item came from the holder of a key, and with a qualified seal, from a named legal entity. It is never evidence of truth. A verdict should record *whose* key signed, the certificate chain, and its revocation status *as checked at a stated time*. Revocation status changes after the fact; see the Nikon case below.
- The signing time inside a signature is the signer's own claim. It cannot support "provably older" unless it is countersigned by an RFC 3161 TSA or anchored to a public log or blockchain.
- Shorter certificate lifetimes and OCSP shutdown mean that a long-lived verdict cannot assume online revocation checks will still work years later. Validation data (chain, CRL snapshot, timestamp) should be captured at check time and archived with the verdict. This is the idea behind long-term validation formats (PAdES/CAdES-LTA; standard reference, not fetched).

### Gaps
- I did not retrieve primary ETSI documents (EN 319 411, EN 319 421/422, EN 319 102-1). Their specifics are not confirmed here.
- No 2026 data on how many QTSPs or qualified timestamps exist EU-wide.
- No confirmed 2026 source on document-signing (non-TLS) CA compromises.

## 2. Content provenance: C2PA / Content Credentials, soft binding and watermarks, metadata stripping, security analyses

### Takeaway
C2PA is a signed, chained manifest format. It records who claims to have made or edited an asset, and a hard-binding hash ties the manifest to the asset's bytes. Version 2.2 (May 2025) is the analysed baseline, and later versions (2.3 and 2.4) are reported. Adoption is real at the capture end (Leica, Sony, Nikon, Pixel 10) and the generation end (Adobe, OpenAI, Google), but weak at distribution: most platforms strip manifests on upload. Watermarks and fingerprints used as "soft bindings" let a stripped manifest be looked up again. 2026 security work (IACR ePrint 2026/804; arXiv 2604.24890) finds that C2PA "does not yet provide the guarantees required for reliable deployment." The main problems are lax revocation and inconsistent timestamp handling.

### Cited Findings
- **Spec version.**
  - The official C2PA Technical Specification 2.2 and Implementation Guidance 2.2 (dated 2025-04-22) are hosted at spec.c2pa.org — [C2PA Spec 2.2 PDF](https://spec.c2pa.org/specifications/specifications/2.2/specs/_attachments/C2PA_Specification.pdf); [Guidance 2.2](https://spec.c2pa.org/specifications/specifications/2.2/guidance/_attachments/Guidance.pdf).
  - Secondary sources disagree on what is current. One says 2.4 was released in April 2026 — [casrai.org guide](https://casrai.org/guides/c2pa-content-credentials-explained). Another lists 2.3 as the current draft — [c2paviewer.com](https://c2paviewer.com/articles/what-is-c2pa).
  - An October 2026 arXiv benchmark refers to "C2PA spec 2.4" and its soft-binding provisions — [arXiv 2610.04151](https://arxiv.org/pdf/2610.04151).
  - The current version number and release date are UNVERIFIED from the primary site.
- **ISO standardisation.** One guide says the architecture is on the ISO fast track as ISO/DIS 22144 (a draft, not yet published) — UNVERIFIED, from search-summary sources about C2PA 2026 ([textsight.ai](https://www.textsight.ai/blog/c2pa-content-credentials-guide/), [afip.org](https://afip.org/guides/c2pa-complete-guide/)).
- **Adoption claims from 2026 secondary sources (all UNVERIFIED against primary sources).**
  - OpenAI attaches credentials to ChatGPT and DALL·E API images. Midjourney does not embed C2PA as of early 2026.
  - Google reads C2PA for "About this image."
  - Microsoft began adding C2PA to M365 content in February 2026.
  - The Content Authenticity Initiative (CAI) is claimed to have more than 6,000 members.
  - Sources: [textsight.ai](https://www.textsight.ai/blog/c2pa-content-credentials-guide/); [sammapix](https://www.sammapix.com/blog/what-are-content-credentials-c2pa); [aibuzz.blog](https://aibuzz.blog/ai-watermarking-vs-metadata-vs-fingerprinting/).
  - A claim that TikTok labelled 1.3 billion AI videos appears only on blog-type sites (UNVERIFIED).
- **Why metadata gets stripped.** Several sources agree that most content shared on social platforms loses its credentials on upload. Re-saving, screenshotting and platform transcoding all strip hard-bound manifests — [chronoverify.com](https://chronoverify.com/blog/what-are-content-credentials-c2pa); [SoftwareSeni, C2PA adoption 2026](https://www.softwareseni.com/c2pa-adoption-in-2026-hardware-platforms-and-verification-reality/) (secondary).
- **Soft binding.**
  - C2PA allows a manifest to carry soft bindings: watermarks or fingerprints that let a stripped asset be re-linked to a manifest stored in a repository. The spec says a soft binding "should not be used as a hard binding." An open-licence benchmark of soft bindings for images, audio and video was published in October 2026 — [arXiv 2610.04151](https://arxiv.org/pdf/2610.04151).
  - A C2PA spec GitHub issue argues that commodity tools now strip the soft-binding (text-watermark) layer, not just manifests — [c2pa-org/specifications issue #128](https://github.com/c2pa-org/specifications/issues/128).
- **Watermark robustness (self-reported by open-source projects, UNVERIFIED independently).**
  - Production SynthID image marks stayed detectable after metadata stripping and several JPEG re-encodes. After C2PA was stripped without touching pixels, OpenAI's provenance API still flagged SynthID.
  - "No public decoder responds to production SynthID," so attacks on open watermark schemes may not transfer to it.
  - Adobe TrustMark survived a 0.25 px / 32 dB micro-warp attack in 100% of the tests.
  - Source: [wiltodelta/remove-ai-watermarks research notes](https://github.com/wiltodelta/remove-ai-watermarks/blob/main/docs/synthid-removal-research.md).
  - A separate 2026 arXiv paper addresses provably secure diffusion watermarking "against removal adversaries with batched detector access." This implies that unrestricted detector access is itself an attack vector — [arXiv 2610.39189](https://arxiv.org/pdf/2610.39189).
- **IACR ePrint 2026/804**, "Verifying Provenance of Digital Media: Security Analysis of C2PA and its Implementation" (Enis Golaszewski et al.; also at mdsoar.org). Source: [ePrint 2026/804](https://eprint.iacr.org/2026/804); [PDF](https://eprint.iacr.org/2026/804.pdf); [MDSOAR record](https://mdsoar.org/items/aaf8a809-6b8d-498d-a362-9c1632dc11b3) (abstract via search snippet only).
  - Scope: the specifications (v2.2), selected claim-validator implementations, and the conformance program (v0.1). The authors call their formal-methods analysis of C2PA's core protocols the first of its kind.
  - Timestamps: claim generators and validators disagree on how to handle the trusted timestamp, so one claim can carry competing timestamps.
  - Revocation: "Inadequate certificate revocation policies cause conforming validators to accept manifests signed with known-compromised certificates, violating all security goals."
  - Conclusion: "C2PA does not yet provide the guarantees required for reliable deployment."
- **Companion arXiv 2604.24890**, "Verifying Provenance of Digital Media: Why the C2PA Specifications Fall Short" (April 2026). It says the vulnerabilities span versions 2.2–2.4. It documents that Nikon revoked a camera certificate, yet more than six months later Adobe Inspect still reported the signature as valid while Verifieddit reported it invalid — [arXiv 2604.24890 (PDF)](https://arxiv.org/pdf/2604.24890); [HTML v1](https://arxiv.org/html/2604.24890v1).
- **Valid but misleading manifests.** A 2026 arXiv paper shows a C2PA-compliant editing tool can sign AI-generated content with a valid manifest claiming only human editing: "Cryptographic validity does not entail semantic truthfulness" — [arXiv 2603.02378](https://arxiv.org/html/2603.02378).
- **C2PA timestamping in practice.** The Hacker Factor blog reports that on the Pixel 10, the manifest's signed timestamp and the TSA's notarization time disagree. It also notes that the signing process sends an image digest to a remote TSA, which has privacy implications. This is one critical, independent analyst; Google's response is unknown — [Hacker Factor: "Google Pixel 10 and Massive C2PA Failures"](https://www.hackerfactor.com/blog/index.php?%2Farchives%2F1077-Google-Pixel-10-and-Massive-C2PA-Failures.html=).

### Inferences
- For newscash, a C2PA manifest is an *origin claim with a self-asserted or TSA-backed time*. Treat a valid manifest as "issuer X vouches for history H." Do not treat it as "the scene is real." Absence of a manifest is near-zero evidence of fakery, because stripping is the norm.
- Do not trust a validator's green tick. Ecosystem validators disagree on revocation (Adobe Inspect vs Verifieddit) and on timestamps. Newscash agents should run their own validation (e.g. c2patool or c2pa-rs) and record the trust list version, the revocation data used, and which timestamp was relied on.
- The C2PA TSA timestamp is the part that supports "existed by T." It is only as strong as the TSA (see section 4). Re-anchor important earliest copies independently.
- Soft bindings (SynthID, TrustMark) are better at *re-finding* provenance than proving it. A watermark hit says "a generator/issuer that embeds this mark probably produced this." It does not say when.

### Gaps
- Primary confirmation of the current C2PA spec version (2.3 or 2.4) and its release date; c2pa.org was blocked.
- Primary data on which major platforms (Meta, YouTube, TikTok, X, LinkedIn) *preserve and display* manifests in 2026; only secondary claims were found.
- Whether the C2PA response to ePrint 2026/804 (e.g. mandatory revocation checking, or a timestamp rule in v2.3/2.4) has shipped.
- Independent (non-vendor) robustness evaluations of production SynthID and TrustMark.

## 3. Camera and device hardware attestation (Leica, Sony, Nikon, Pixel, Samsung, Truepic, Android/iOS key attestation); analog hole

### Takeaway
Capture-time signing puts a key in secure hardware: a camera secure chip, Android StrongBox/Titan M2, or a Snapdragon secure processing unit. It signs a C2PA manifest at capture. This proves that a genuine device and app produced these pixels and claims, and nothing more. It cannot tell a real scene from a photographed screen; the recapture or "analog hole" attack was demonstrated at USENIX Security 2025. It is only as good as firmware and key hygiene: Nikon had to revoke every Z6 III certificate in 2025, and Android keybox leaks let malware forge attestations.

### Cited Findings
- **Leica.** The M11-P (announced late October 2023) was the first camera with built-in Content Credentials. It signs manifests with a key stored in a secure chipset — [IEEE Spectrum](https://spectrum.ieee.org/amp/leica-camera-content-credentials-2666256064) (older fact, 2023). Later Leica bodies (M11-D, SL3-S) reportedly need signing enabled in settings — [lumethic.com camera list](https://www.lumethic.com/en/articles/cameras-with-c2pa-content-credentials) (secondary).
- **Sony.** Reported as the first maker to sign *video* with C2PA on production cameras (late 2025). Others credit the PXW-Z300 as the first C2PA video camera, and Sony's camera-authenticity workflow expanded to more bodies in October 2025. The "first" claim is contested — [lumethic.com](https://www.lumethic.com/en/articles/cameras-with-c2pa-content-credentials); [truescreen.io](https://truescreen.io/articles/c2pa-standard-history-limitations/) (secondary, UNVERIFIED).
- **Nikon Z6 III failure (September 2025).**
  - A photographer known as "Horshack" used the camera's multiple-exposure mode to get it to sign an image from a non-C2PA camera, and later got an AI-generated image to pass validation.
  - Nikon said the issue was discovered on 4 Sept in firmware 2.00, suspended its authenticity service, and declared all certificates issued from launch to suspension invalid.
  - Dates conflict: Digital Camera World dated its article 24 Sept 2025, while arXiv 2604.24890 says Nikon revoked the certificate in November 2025.
  - Common validators did not check revocation by default, so revoked-cert images still passed. PetaPixel noted the fix needs validator changes too.
  - The Nikon service was reported still offline as of early 2026 (UNVERIFIED for later 2026).
  - Sources: [Digital Camera World](https://www.digitalcameraworld.com/photography/photojournalism/nikon-revokes-all-c2pa-image-authenticity-certificates-after-major-vulnerability-exposed); [PetaPixel, 2025-09-22](https://petapixel.com/2025/09/22/nikon-cant-fully-solve-the-z6-iiis-c2pa-problems-alone/); [DPReview forum deep dive](https://www.dpreview.com/forums/threads/my-z6-iii-c2pa-deep-dive.4814940/); [c2paviewer Nikon article](https://c2paviewer.com/articles/nikon-cameras-c2pa); [arXiv 2604.24890](https://arxiv.org/html/2604.24890v1).
- **Google Pixel 10 (September 2025).** Source for the official claims: [Google blog: "How Pixel and Android are bringing a new level of trust to your images with C2PA Content Credentials"](https://blog.google/security/pixel-android-trusted-images-c2pa-content-credentials/); [The Hacker News, Sept 2025](https://thehackernews.com/2025/09/google-pixel-10-adds-c2pa-support-to.html).
  - Android Key Attestation is built on DICE and Remote Key Provisioning to chain trust from boot to the OS.
  - C2PA claim-signing keys are generated and stored in Android StrongBox on the Titan M2 chip.
  - Certificates are designed to be anonymous: Google CAs "verify what is being used (a genuine app on a secure device) without ever knowing who is using it."
  - "On-device trusted time-stamps" keep images trusted after certificate expiry, even when captured offline.
  - Secondary sources claim the Pixel 10 signs every native-camera photo by default, with Assurance Level 2 conformance — [Brevis blog, 2026-05-07](https://blog.brevis.network/2026/05/07/c2pa-setup-guide-turning-on-content-credentials-on-your-camera-or-phone/) (UNVERIFIED).
  - Critique: [Hacker Factor](https://www.hackerfactor.com/blog/index.php?%2Farchives%2F1077-Google-Pixel-10-and-Massive-C2PA-Failures.html=) (see section 2).
- **Samsung Galaxy S25.** Most sources say credentials appear only on images edited with Galaxy AI tools. One guide claims the Snapdragon 8 Elite also signs ordinary captures, but this conflicts with the rest (UNVERIFIED) — [truescreen.io](https://truescreen.io/articles/c2pa-standard-history-limitations/); [lumethic.com camera check](https://www.lumethic.com/en/tools/c2pa-camera-check); [Brevis](https://blog.brevis.network/2026/05/07/c2pa-setup-guide-turning-on-content-credentials-on-your-camera-or-phone/).
- **Truepic and Qualcomm.** Truepic co-founded C2PA in 2021 with Adobe, Arm, BBC, Intel and Microsoft. It ships the Truepic Lens SDK for C2PA-signed capture inside iOS and Android apps. In 2023 Truepic partnered with Qualcomm so Snapdragon 8 Gen 3 could support Content Credentials (older fact; shipping-phone adoption UNVERIFIED) — [IEEE Spectrum](https://spectrum.ieee.org/amp/leica-camera-content-credentials-2666256064); [SoftwareSeni](https://www.softwareseni.com/how-c2pa-content-credentials-work-and-what-their-limits-are/).
- **Android key attestation attacks.**
  - Promon found malware ("Hirudo") using a leaked attestation keybox. Both private keys matched their leaf certificates, chains validated to Google's published root, and neither key was on Google's revocation list at the time. The keys have since been revoked — [Promon](https://promon.io/security-news/watching-the-apps-we-protect-how-we-found-hirudo-by-accident).
  - Black Hat USA 2025 had a talk titled "Breaking Chains: Hacking Android Key Attestation" — [slides](https://i.blackhat.com/BH-USA-25/Presentations/US-25-Gonzalez-BreakingChains-Hacking-Android-Key-Attestation-Wednesday.pdf).
  - Quarkslab described bypassing hardware attestation — [Quarkslab](https://blog.quarkslab.com/bypassing-android-hardware-attestation.html).
  - Google is reported to be rotating the attestation root to ECDSA P-384 through 2026, with remote-key-provisioning devices getting a new root from February 2026 (secondhand, UNVERIFIED) — [privacyportal.co.uk](https://www.privacyportal.co.uk/blogs/free-rooting-tips-and-tricks/android-16-remote-key-provisioning-what-it-means-for-root-users).
- **iOS App Attest / DeviceCheck.**
  - DeviceCheck only lets an app set and query two bits per device.
  - On a jailbroken device, an attacker can tamper with app code at runtime without changing the app's TeamID or BundleID.
  - "Device farms" of genuine iPhones can mint valid App Attest tokens for scripts.
  - These are vendor sources; no Apple advisory was found — [Guardsquare](https://www.guardsquare.com/blog/android-and-ios-app-attestation); [Approov](https://approov.io/blog/limitations-of-apple-devicecheck-and-apple-app-attest).
- **Analog hole / recapture.**
  - **Chimera** (UCLA, USENIX Security 2025) photographs a screen with tuned camera settings to produce cryptographically signed fake images that fool both deepfake and recapture detectors — [USENIX Sec 2025 Park et al. PDF](https://www.usenix.org/system/files/usenixsecurity25-park.pdf).
  - **Scoop** (Microsoft Research, USENIX Security 2025) calls recapture a core weakness of every provenance-based scheme and proposes a mitigation. Its authors note that most recapture detectors need prior knowledge of the display medium and camera, both of which the attacker controls — [USENIX presentation page](https://www.usenix.org/conference/usenixsecurity25/presentation/liu-yuxin); [slides](https://www.usenix.org/system/files/sec25_slides_liu-yuxin.pdf).
  - RealSeal notes that screen recordings can be made to show fake depth to a C2PA camera — [arXiv 2411.17684](https://arxiv.org/html/2411.17684v1).

### Inferences
- A hardware-signed capture is the strongest available evidence of *origin*: this device or app made this file, unedited since. It is decent evidence of *capture time* only if a TSA or trusted on-device clock countersigns it. It is not evidence that the scene is real. Newscash should treat it as raising the cost of fabrication, not ruling it out.
- Trust is fleet-wide and revocable after the fact. One firmware bug (Nikon) or keybox leak (Hirudo) can invalidate a whole class of evidence retroactively. Verdicts relying on device signatures should note the device model and firmware, and be re-checked when revocations land. This fits newscash's expiring-verdict design well.
- Combining capture signing, an independent timestamp, and corroborating independent captures (other angles, other devices) is far stronger than any single signed file.

### Gaps
- Primary confirmation of the Pixel 10 assurance level, and of whether Samsung signs native captures.
- iPhone: no confirmed native C2PA capture signing by Apple's Camera app as of November 2026. I found no source either way (UNVERIFIED).
- The current state of the Nikon service, and any Leica or Sony security incidents.

## 4. Trusted timestamping: RFC 3161 / eIDAS qualified timestamps; blockchain anchoring (OpenTimestamps on Bitcoin, Ethereum)

### Takeaway
Both families prove the same thing: this hash existed no later than time T. Neither proves who created the content or that it is true. RFC 3161 gives second-level precision cheaply, but you must trust the TSA's key, clock and continued certificate validity. eIDAS "qualified" status adds a legal presumption of accuracy (Art. 41) but not trustlessness. OpenTimestamps gives a free, trust-minimised upper bound anchored in Bitcoin's proof of work. Its precision is coarse (hours of latency; block times can drift by up to about 2 hours), but anyone with block headers can check it. Ethereum anchoring is finer (around 12-second slots after proof of stake) at a small per-anchor gas cost.

### Cited Findings
- **RFC 3161 is a format, not a trust guarantee.** Holding a token says nothing about how trustworthy the issuing TSA is — [blockchainsign.io RFC 3161 vs blockchain](https://blockchainsign.io/blog/rfc-3161-vs-blockchain-timestamping); [instampy.fr](https://www.instampy.fr/en/blog/06-digital-timestamping-what-certification-claims-really-hide) (vendor/secondary).
  - Mechanism: the client sends a hash, and the TSA returns a signed TimeStampToken containing the hash, genTime, policy OID and serial number — [RFC 3161](https://www.rfc-editor.org/rfc/rfc3161) (standard reference, not fetched).
- **eIDAS Arts. 41–42.**
  - Art. 41: a non-qualified timestamp cannot be denied legal effect merely for being non-qualified, but only a *qualified* timestamp carries a presumption of accuracy of date and time and of data integrity.
  - Art. 42 requirements: undetected change to the data must be reasonably impossible, the time must be tied to UTC, and the token must be signed or sealed by a QTSP on the EU Trusted List.
  - Sources: [truescreen.io on Art. 41](https://truescreen.io/articles/qualified-electronic-timestamps-legal-value/); [getproofanchor guide 2026](https://getproofanchor.com/blog/eidas-qualified-timestamps-complete-guide-2026) (vendor).
- **TSA operations.** QTSP practice statements commit to stop issuing tokens if the clock drifts beyond its accuracy bound until resynchronised. GlobalSign's statement includes a "threat analysis against attacks on time-signals" section (contents not retrieved) — [GlobalSign eIDAS QTSA Practice Statement](https://www.globalsign.com/en/repository/GlobalSign_eIDAS_Qualified_Timestamping_Practice_Statement_final.pdf); [Entrust EU QTSA Practice Statement, 2023-12-01](https://www.entrust.com/sites/default/files/documentation/licensingandagreements/ecs/eeu-tps-20231201v1-1_en.pdf).
- **OpenTimestamps (OTS) design** (Peter Todd, 2016; older but still the canonical description) — [petertodd.org OTS announcement](https://petertodd.org/2016/opentimestamps-announcement).
  - Calendars aggregate unlimited hashes into a Merkle tree and commit its root in one Bitcoin transaction, so stamping is free to users.
  - The calendar's clock is not the evidence; the Bitcoin block header time is.
- **OTS operational facts.**
  - A pending proof has no Bitcoin attestation and cannot be verified until it is upgraded. After `ots upgrade`, the .ots file contains the full path to the block and no longer depends on the calendar — [ab21tor/opentimestamps-server (unofficial operator fork)](https://github.com/ab21tor/opentimestamps-server); [timebinder.io comparison](https://timebinder.io/compare/timebinder-vs-opentimestamps/) (vendor).
  - Latency is typically several hours — [stampd.org](https://stampd.org/opentimestamps-trustless-proof/) (secondary).
  - A June 2026 preprint found that one of the three official OTS calendars did not respond to any of its 50 requests. User cost is "$0 (calendar absorbs fee)" — [arXiv 2606.10625 "snaproot"](https://arxiv.org/pdf/2606.10625).
- **Bitcoin time precision.** A block's timestamp must exceed the median of the previous 11 blocks (Median Time Past, BIP 113) and be no more than about 2 hours ahead of nodes' network-adjusted time. So a block timestamp can legitimately be off from wall-clock time by up to about 2 hours. Bitcoin anchoring is "not suitable for applications requiring sub-minute precision," and OTS-style batching adds delay — [IETF draft-fassbender-scitt-time-anchor-05](https://www.ietf.org/archive/id/draft-fassbender-scitt-time-anchor-05.html); [Spark glossary](https://www.spark.money/glossary/bitcoin-timestamp-server); [MDPI Applied Sciences 15(23):12722, 2025](https://www.mdpi.com/2076-3417/15/23/12722).
- **IETF work bridging TSAs and Bitcoin.** An Internet-Draft, "Bitcoin-Anchored Temporal Proof for Transparency Services" (SCITT), exists at revision -05. MDPI 2025 describes "standard-compliant blockchain anchoring for timestamp tokens," i.e. anchoring RFC 3161 tokens on-chain — [IETF draft](https://www.ietf.org/archive/id/draft-fassbender-scitt-time-anchor-05.html); [MDPI](https://www.mdpi.com/2076-3417/15/23/12722).
- **Ethereum anchoring.**
  - Cost: publishing a 32-byte root costs about 23,176 gas, roughly 0.00046 ETH at 20 gwei. Layer 2 networks cut this by 1–2 orders of magnitude — [MDPI 2025](https://www.mdpi.com/2076-3417/15/23/12722).
  - An older (around 2020) study found the mean accuracy of Ethereum timestamping was about half the inter-block time, with deviations of up to a few tens of seconds. It reported a cost of about 0.00008676 ETH per timestamp — [ScienceDirect, Information Processing & Management](https://www.sciencedirect.com/science/article/abs/pii/S0306457320309602) (older; pre-proof-of-stake).
  - Post-Merge Ethereum uses fixed 12-second slots (standard reference, not fetched; UNVERIFIED here).
  - No specific findings on the Ethereum Attestation Service (EAS) came up (gap).

### Inferences
- For "provably older," the strongest cheap evidence for newscash is an independent anchor of the content hash, made at or near first sight.
  - Practical recipe: (1) take an RFC 3161 token from at least one, ideally two, independent TSAs, preferably qualified, for second-level precision and legal weight; (2) also OTS-stamp the same hash, or a Merkle root of a batch of hashes, for operator-independent durability; (3) upgrade and store the full .ots proof, so it survives calendar loss.
- State precision honestly. With Bitcoin alone, "older" means older by more than a few hours. With a TSA, it means older by seconds, but trust-dependent. Neither can prove ordering of two events within one OTS batch window.
- A timestamp proves the hash existed by T, not that the content was *first* published then. Someone could timestamp a fabricated "old" document today and claim it is old. The timestamp would show today's date, but a forger can also timestamp many variants in advance ("pre-registering" predictions). So "older" evidence should come from parties with no stake in the claim. Many hashes stamped by one interested party are weak evidence.
- RFC 3161 tokens decay when TSA certificates expire or are revoked. Archive the TSA chain plus CRLs, and re-timestamp periodically (archive timestamps à la RFC 4998 ERS; standard reference, not fetched). The blockchain proof does not decay this way.

### Gaps
- Current Bitcoin fee levels and OTS calendar operators as of late 2026; the opentimestamps.org fetch was blocked.
- No 2024–2026 incident found of a qualified TSA issuing wrong times or being compromised. Absence of evidence is noted, not evidence of absence.
- EAS-specific usage and costs.

## 5. Transparency logs: Certificate Transparency (RFC 6962/9162), Sigstore/Rekor, Trillian / Tessera / tiled Merkle logs

### Takeaway
Append-only Merkle logs make *omission and rewriting* detectable. Anyone can verify an inclusion proof against a signed tree head, and consistency proofs show the log only grew. Gossip and witnessing detect split views. CT is mandatory in Chrome and Apple browsers and has moved in 2025 to cheap "static" tiled logs (static-ct-api). Sigstore's Rekor v2 (GA October 2025) uses the same tiled design on Trillian-Tessera. This is the closest existing model for newscash's tamper-evident public verdict record. The operator can still refuse to include entries or lie about time, but cannot silently rewrite history if others monitor and witness.

### Cited Findings
- **Standards.** RFC 9162 (CT v2.0) is the current spec, obsoleting RFC 6962, but browser implementations are still based on RFC 6962 — [MDN Certificate Transparency](https://developer.mozilla.org/en-US/docs/Web/Security/Public_key_pinning).
- **Mechanism** (standard reference, not fetched): logs return a signed certificate timestamp (SCT), a promise to include the certificate within the log's maximum merge delay (MMD), and publish Signed Tree Heads. Clients and monitors verify Merkle inclusion and consistency proofs — [RFC 6962](https://www.rfc-editor.org/rfc/rfc6962); [RFC 9162](https://www.rfc-editor.org/rfc/rfc9162).
- **Chrome policy shift to static logs.**
  - Before 1 Apr 2025, all logs had to follow RFC 6962. From 1 Apr 2025, operators could also submit logs following the C2SP static-ct-api. Static-ct-api logs must have an MMD of no more than 1 minute — [Chrome CT log policy](https://googlechrome.github.io/CertificateTransparency/log_policy.html); [ct-policy announcement](https://groups.google.com/a/chromium.org/g/ct-policy/c/HBFZHG0TCsY).
  - The rollout was staged: first at most one SCT could come from a static log, then parity with RFC 6962 logs.
  - A November 2025 thread proposed removing the "at least one RFC 6962 log" requirement, citing "rapid adoption of static-ct-api, with Qualified and/or Usable logs from 3 operators, using 2 different software implementations." Whether this took effect is UNVERIFIED — [ct-policy: removal of one-6962-log requirement](https://groups.google.com/a/chromium.org/g/ct-policy/c/amrnTiDFdwM).
  - Cloudflare built a static CT log, "Azul" — [Cloudflare blog](https://blog.cloudflare.com/azul-certificate-transparency-log/) (date not shown).
- **Sigstore Rekor v2.**
  - It replaces Trillian with Trillian-Tessera and serves C2SP tlog-tiles: immutable, cacheable tiles instead of a database queried per entry.
  - It is sharded by period (e.g. `log2025-1.rekor.sigstore.dev`).
  - GA was announced (dated October 2025 by a secondary source). Support shipped in Cosign v2.6.0 and the Go, Python and Java clients.
  - Clients get the current shard and a TSA through a TUF-distributed SigningConfig.
  - Sources: [Sigstore blog: Rekor v2 GA](https://blog.sigstore.dev/rekor-v2-ga/); [Rekor v2 alpha](https://blog.sigstore.dev/rekor-v2-alpha/); [sigstore/rekor-tiles](https://github.com/sigstore/rekor-tiles); [NVIDIA doc on Rekor v2 signing](https://docs.nvidia.com/aicr/contributor-guide/rekor-v-2-signing); [DEV Community deep dive](https://dev.to/kanywst/sigstore-deep-dive-unmasking-the-magic-behind-keyless-verification-lmh).
- **TesseraCT.** Sigstore Helm charts include a "Tiles-based certificate log (TesseraCT)" — [sigstore/helm-charts releases](https://github.com/sigstore/helm-charts/releases).
- **Precedent for log timestamps carrying weight.** Chrome's Entrust distrust used SCT dates to decide which certificates stayed trusted — [HN discussion](https://news.ycombinator.com/item?id=40812833) (see section 1).

### Inferences
- Newscash's verdict store maps directly onto a tiled transparency log: each verdict, evidence hash and expiry is a log entry. Signed checkpoints can be co-signed by independent witnesses and periodically anchored to Bitcoin via OTS. That gives cheap public verifiability (static files on a CDN), detection of rewriting, and an operator-independent "no later than" for each checkpoint.
- What logs do not prove: entry truth, or that the operator logged something *promptly*. The MMD and the operator's time are trusted. Anchoring checkpoints externally bounds the operator's ability to backdate.
- A Rekor-like design also suggests how to sign verdicts without long-lived agent keys: short-lived certificates bound to an identity, plus log inclusion (Sigstore's "keyless" model).

### Gaps
- Whether Chrome finalised parity for static-ct-api logs or dropped the RFC 6962 requirement in 2026.
- No source found on witness/cosignature networks (C2SP tlog-witness) adoption in 2026.
- No 2024–2026 CT log failure incidents retrieved (e.g. logs disqualified for split views or downtime).

## 6. Web archives: Wayback Machine, archive.today, Perma.cc, national libraries, WARC/WACZ and signed archives

### Takeaway
Web archives are the main source of "earliest copy" evidence, but almost all of it depends on trusting the operator. The Wayback Machine's capture time and content are the Internet Archive's word. It was breached and taken offline in October 2024 and has faced repeated outages. US courts (5th Cir. 2022) hold that it is not self-authenticating. archive.today is anonymous, has been targeted by an FBI subpoena (October 2025), and used visitors' browsers in a DDoS (January 2026). WACZ signing (Webrecorder, Perma.cc co-authored) is the main route to independently verifiable captures: the archive signs with its domain certificate and adds an RFC 3161 timestamp. Its adoption is still niche.

### Cited Findings
- **Internet Archive breach and outages (October 2024).**
  - On 9 Oct 2024 a breach exposed about 31 million user records, alongside DDoS attacks that one source says were unrelated.
  - On 20 Oct 2024 a second intrusion used unrotated API tokens to access the Zendesk support system (tickets back to 2018; one source says 800,000+ tickets). GitLab tokens were also implicated.
  - The Wayback Machine came back read-only on 14 Oct and was fully restored later that month.
  - Sources: [BleepingComputer](https://www.bleepingcomputer.com/news/security/internet-archive-hacked-data-breach-impacts-31-million-users/); [HackRead](https://hackread.com/internet-archive-archive-org-hacked-for-second-time/); [nhimg.org](https://nhimg.org/the-internet-archive-breach); [archivarix blog](https://archivarix.com/en/blog/webarchive-2026/).
- **Later outages.**
  - A data-centre power failure caused an Internet Archive outage — [DCD](https://www.datacenterdynamics.com/en/news/data-center-power-failure-causes-internet-archive-outage/) (date not shown in result).
  - A blog counts 12 outage notices on the Archive's Bluesky account between February 2025 and August 2026 (UNVERIFIED) — [picklog.cc](https://www.picklog.cc/blog/wayback-machine-not-working).
- **Legal threats.**
  - *Hachette v. Internet Archive*: the district court ruled for the publishers in March 2023, the Second Circuit affirmed in September 2024, and the IA said in December 2024 it would not seek further review. The case concerned Open Library lending, not Wayback snapshots — [Wikipedia](https://en.wikipedia.org/wiki/Hachette_v._Internet_Archive).
  - *UMG v. Internet Archive* (the Great 78 Project; up to about $621M sought) settled confidentially in September 2025 and was dismissed on 16 Oct 2025 — [Wikipedia](https://en.wikipedia.org/wiki/Universal_Music_Group_v._Internet_Archive).
  - Some publishers block IA crawlers. The New York Times reportedly blocks archive.org entirely (UNVERIFIED) — [archivarix](https://archivarix.com/en/blog/webarchive-2026/).
- **Courts on Wayback evidence.**
  - The Fifth Circuit (*Weinhoffer*, 2022) held that Wayback evidence is not self-authenticating and refused judicial notice. One reason given is that the Archive's own terms disclaim accuracy — [eDiscovery Today, 2022-04-25](https://ediscoverytoday.com/2022/04/25/wayback-machine-evidence-not-self-authenticating-rules-fifth-circuit-ediscovery-case-law/).
  - Australian courts have been more receptive when given evidence of how the Wayback Machine works (*Home Grown Brands*; *Pinnacle* held its screenshots are not hearsay) — [Norton Rose Fulbright](https://www.nortonrosefulbright.com/en/knowledge/publications/57e50249/using-screenshots-from-the-wayback-machine-in-court-proceedings); [Lexology](https://www.lexology.com/library/detail.aspx?g=3a06c15a-cc90-408a-bd7d-335bb5cb91d6).
- **archive.today.**
  - The FBI subpoenaed the registrar Tucows (dated 30 Oct 2025) for the anonymous operator's identity, billing and connection records, with a non-disclosure request. The site published the subpoena — [TechSpot](https://www.techspot.com/news/110179-fbi-investigating-shadowy-owner-web-snapshot-service-archivetoday.html); [Yahoo News](https://www.yahoo.com/news/articles/fbi-targeting-popular-anti-paywall-213000408.html).
  - The site injected a script that made visitors' browsers DDoS a Finnish blogger, Jani Patokallio (reported January 2026) — [Cybernews](https://cybernews.com/security/archive-today-launches-ddos-directing-visitors-to-attack-blog/).
  - No source found alleging altered captures. But an operator willing to weaponise visitors' browsers shows it controls the served content unilaterally.
- **WACZ signing.**
  - Webrecorder's specs include "WACZ Signing and Verification" for proof of authenticity — [webrecorder/specs](https://github.com/webrecorder/specs); [specs.webrecorder.net](https://specs.webrecorder.net/); [Webrecorder blog, update on WACZ, 2023-05-03](https://webrecorder.net/blog/2023-05-03-an-update-on-wacz/).
  - A Perma.cc team member says they co-authored the spec, which signs archives "with the domain cert of the archive that created them." Captures made by archiveweb.page are signed by the user and timestamped by a third party via RFC 3161 (forum posts) — [Hacker News](https://news.ycombinator.com/item?id=42972622).
  - Perma's `wacz-signing` library signs and timestamps file hashes. It builds on Webrecorder's authsign but omits the optional cross-signing, and its README speaks of "a future version of Perma" that signs internally. So whether Perma.cc's main service signs WACZs in production is UNVERIFIED — [PyPI wacz_signing](https://pypi.org/project/wacz_signing/).
  - Perma's Scoop tool generates signed WACZ files for single pages — [tools.perma.cc](https://tools.perma.cc/).
  - Browsertrix crawl outputs are "digitally signed to ensure a provable chain of custody" — [Browsertrix](https://webrecorder.net/browsertrix/).
  - Starling Lab and AP experimented with a signed WACZ for an embedded tweet — [search summary of Webrecorder/Perma material](https://webrecorder.net/blog/2022-08-17-permacc-upgrades-to-replaywebpage/) (date 2022; older).
- **National libraries.** No 2024–2026 specifics retrieved (gap). Legal-deposit web archives such as the UK Web Archive and BnF exist but were not researched here.

### Inferences
- For newscash, a Wayback or archive.today timestamp is operator-attested evidence. It is useful and usually honest, but neither verifiable nor tamper-evident to third parties. Treat a single unsigned archive capture as moderate evidence. Treat captures by two independent archives near the same time as much stronger.
- Better practice for newscash's own earliest copies: (1) capture to WACZ itself (Browsertrix, Scoop or archiveweb.page); (2) sign the WACZ; (3) RFC 3161-timestamp its hash and OTS-anchor it; (4) also submit to the IA and to archive.today, for independent operator copies. That creates an earliest copy that is independently timestamped and integrity-checkable without trusting newscash.
- Capture-time manipulation risks:
  - the server shows different content to archive crawlers (cloaking);
  - later "patch" captures mix resources from different times into one replay (temporal incoherence);
  - the operator edits or deletes captures;
  - site owners request exclusion, so evidence disappears.
  - These are known risks, but no source was retrieved this session documenting them, so they are UNVERIFIED as cited claims. Signed WACZ addresses integrity after capture, not cloaking at capture.

### Gaps
- Primary IA blog posts on 2025–2026 outages, and any 2026 legal actions threatening the Wayback Machine itself; blog.archive.org was not fetched.
- Documented cases of manipulated or forged Wayback or archive.today captures; none found.
- Whether Perma.cc signs captures in production in 2026.
- National library web-archive policies (legal deposit, access restrictions, timestamp practices).

## 7. Hash databases and perceptual hashing for known content (PhotoDNA, GIFCT, StopNCII, NSRL)

### Takeaway
Hash-matching services answer "is this a known item?" They match exactly (cryptographic hashes: MD5 in StopNCII video, NSRL) or approximately (perceptual hashes: PhotoDNA, PDQ). They say nothing about time or origin, unless the database records when a hash was first added, and that record is operator-attested. Perceptual hashes are now shown to be collision-prone. Exact NeuralHash collisions and PhotoDNA near-collisions appear in a USENIX Security 2026 paper. So matches are leads, not proof. For newscash, perceptual hashing is mainly useful for *finding earlier copies* of re-circulated media (the "old photo, new claim" pattern), not for proving anything by itself.

### Cited Findings
- **Collision attacks.**
  - "Breaking Widely Deployed Perceptual Hash Functions: Black-Box Collisions in Apple NeuralHash and Microsoft PhotoDNA" (USENIX Security 2026; also IACR ePrint 2024/1869). It claims "the first work to demonstrate exact collisions in NeuralHash and to identify near-collisions in PhotoDNA at such low thresholds" (PhotoDNA is a 1152-bit hash). It concludes that current designs are unsuitable for large-scale client-side scanning, citing high false-positive and false-negative rates — [USENIX Sec 26 presentation](https://www.usenix.org/conference/usenixsecurity26/presentation/leblanc-albarel); [prepub PDF](https://www.usenix.org/system/files/conference/usenixsecurity26/sec26_prepub_leblanc-albarel.pdf); [ePrint 2024/1869](https://eprint.iacr.org/2024/1869).
  - Earlier: NeuralHash collisions were generated within days of its 2021 extraction ([neural-hash-collider](https://github.com/anishathalye/neural-hash-collider); older). FAccT 2022 showed forced collisions in about 90% of tested images and easy evasion ([Struppek et al., arXiv 2111.06628](https://arxiv.org/pdf/2111.06628)).
  - A December 2024 arXiv paper demonstrates *inversion* attacks, which reconstruct images from perceptual hashes, on image-based sexual abuse removal tools — [arXiv 2412.06056](https://arxiv.org/pdf/2412.06056).
- **GIFCT Hash-Sharing Database (since 2017).**
  - It holds hashes of terrorist and violent extremist content for member companies.
  - A START-led review produced recommendations for implementation through 2025 — [GIFCT HSDB Review (Feb 2025)](https://gifct.org/wp-content/uploads/2025/02/GIFCT-24WG-1224-HSDR-Challenges-1.1.pdf); [GIFCT 2024 Annual & Transparency Report (published Jul 2025)](https://gifct.org/wp-content/uploads/2025/07/GIFCT-Annual-and-Transparency-Report-2024.pdf).
  - An older academic snapshot gives about 2.1 million hashes and 12 consortium members with access (outdated) — [Oxford LRIL article](https://academic.oup.com/lril/article/13/1/47/8152419).
- **StopNCII.**
  - It hashes intimate images on the user's device: PDQ or PhotoDNA for photos, MD5 for videos. Only hashes are shared with partners — [StopNCII FAQ](https://stopncii.org/faq/).
  - In 2025 it was protecting 2 million images (+97% over 2024) and had supported more than 785,000 cases — [SWGfL](https://swgfl.org.uk/magazine/stopncii-org-being-used-to-protect-2-000-000-images-online-in-the-fight-against-intimate-image-abuse/).
  - Partners include Facebook, Instagram, Threads, TikTok, Bing, Reddit, Snap, OnlyFans, Pornhub, Niantic and Bitly — [ITU WSIS 2025 listing](https://www.itu.int/net4/wsis/stocktaking/Prizes/2025/Details/17374768445737584).
  - Google announced in September 2025 that it would use StopNCII hashes in Search — [Google blog](https://blog.google/products/search/stopncii-program-partnership/).
  - Microsoft extended StopNCII hashes to Teams Free, OneDrive and Xbox after a Bing pilot that began in September 2024 — [Microsoft On the Issues](https://blogs.microsoft.com/on-the-issues/?p=67603).
- **NSRL.** No source retrieved this session. Background (standard reference, not fetched; UNVERIFIED here): NIST's National Software Reference Library publishes the Reference Data Set (RDS) of cryptographic hashes of known software files. Forensic examiners use it to *exclude* known-good files, not to authenticate content — [NIST NSRL](https://www.nist.gov/itl/ssd/software-quality-group/national-software-reference-library-nsrl).

### Inferences
- For newscash: use perceptual hashing (PDQ is open source) and reverse image search to find the *earliest* indexed copy of a re-circulated image or video. Then rely on that copy's independent archive timestamp, not on the hash match itself. Treat every match as needing human or agent visual confirmation, because collisions and near-collisions are demonstrated.
- Never publish perceptual hashes of sensitive media naively. Inversion attacks can leak content.

### Gaps
- Current GIFCT database size and membership (2025–2026).
- NSRL RDS current version and release cadence.
- Whether any hash-sharing database exposes first-seen timestamps usable as "earliest known" evidence.

## 8. Deepfake and AI-generated content detection: reliability in 2026; detection vs provenance

### Takeaway
Detectors remain unreliable on in-the-wild content. On Deepfake-Eval-2024 (CVPR 2026 workshop), open-source detectors lost about 45–50% of their AUC compared with academic benchmarks. Commercial and fine-tuned models do better but still trail human forensic analysts. Detection is probabilistic and adversarially fragile. Provenance (signatures, timestamps) is deterministic but opt-in and strippable. For newscash, detector output should be low-weight evidence, never decisive, and should carry a stated model version and date.

### Cited Findings
- **Deepfake-Eval-2024** (Chandra et al.) — [CVPR 2026 Workshop (APAI) Open Access](https://openaccess.thecvf.com/content/CVPR2026W/APAI/html/Chandra_Deepfake-Eval-2024_A_Multi-Modal_In-the-Wild_Benchmark_of_Deepfakes_Circulated_in_2024_CVPRW_2026_paper.html); [arXiv 2503.02857](https://arxiv.org/abs/2503.02857v3).
  - The data is in-the-wild deepfakes from social media and detection-platform users in 2024: 88 websites, 52 languages.
  - Open-source detectors' AUC fell by 50% for video, 48% for audio and 45% for images compared with prior benchmarks.
  - Commercial and fine-tuned models "do not yet reach the accuracy of deepfake forensic analysts."
  - Accepted at a CVPR 2026 workshop; arXiv v5 was revised 27 May 2026.
- **Self-reported improvement.** A July 2026 arXiv paper on a "continuously evolving" detection system claims AUC 0.915 on images and 0.822 on video, against a prior best of 0.90 and 0.79 (single-author claim, not independently verified) — [arXiv 2607.13234](https://arxiv.org/html/2607.13234v1).
- **Other evaluations.**
  - "Fit for Purpose? Deepfake Detection in the Real World" (October 2025) — [arXiv 2510.16556](https://arxiv.org/pdf/2510.16556).
  - "VendorBench-100," a cross-paradigm benchmark of vendor image detectors (July 2026) — [arXiv 2607.06254](https://arxiv.org/pdf/2607.06254).
  - Review: "A Review of Tools and Technologies to Combat Deepfakes" — [MDPI Information 17(4):347](https://www.mdpi.com/2078-2489/17/4/347).
  - Detailed numbers from these papers were not retrieved.
- **Adversarial pressure.** Chimera (USENIX Security 2025) crafts recaptured images that fool both deepfake detectors and recapture detectors, while also carrying valid camera signatures — [USENIX Sec 2025 PDF](https://www.usenix.org/system/files/usenixsecurity25-park.pdf).

### Inferences
- Detection and provenance fail in opposite directions. Detectors produce false positives on real media and miss novel generators. Provenance has no false positives on integrity, but gives no signal on most media, which are unsigned or stripped. Newscash should combine them: provenance and timestamps as primary evidence where present; detectors as a weak prior; contextual evidence (older copies, independent corroboration) as the deciding factor.
- Detector verdicts should expire fast, because generators change faster than detectors. This fits newscash's expiry model.

### Gaps
- Figures from VendorBench-100 and "Fit for Purpose?" were not retrieved.
- No independent 2026 evaluation of major commercial detectors (Reality Defender, Hive, Sensity, TrueMedia's successor, etc.) was confirmed.
- Audio deepfake detection specifics for 2026.

## 9. Comparison: who can check cheaply, and whom must you trust?

### Takeaway
Only blockchain anchoring (OpenTimestamps on Bitcoin; to a lesser degree Ethereum) and well-witnessed transparency logs are checkable by anyone without trusting a single operator. Even then, they prove only "existed by T" or "is in the log." Everything that proves *origin* rests on trusting a key issuer: PKI, eIDAS QTSPs, C2PA trust lists, device makers. Archives mostly rest on trusting the archive operator. The robust pattern is to layer evidence: an origin signature, plus an independent timestamp, plus a public log, plus a blockchain anchor of the log checkpoints.

### Cited Findings (summary table; each row's sources are in the sections above)

| System | Proves | Does not prove | Check cost / who can check | Trust root | Notable 2024–26 failures |
|---|---|---|---|---|---|
| X.509 / CMS signatures | key holder signed bytes; integrity | truth; signing time (self-asserted) | cheap, offline, anyone with the chain; revocation needs online data | CAs / root stores | Entrust distrust 2024 ([Chromium](https://www.chromium.org/Home/chromium-security/quarterly-updates/)); OCSP shutdown 2025 ([nhimg](https://nhimg.org/certificate-outage-and-pki-statistics-guide)) |
| eIDAS QES / QSeal | legally identified signer / legal entity; presumption of integrity | truth | cheap; validation needs the EU Trusted List | QTSPs + supervisory bodies | no 2024–26 incident found (gap) |
| C2PA manifests | claimed edit history, signed by issuer; hard-bound integrity | scene reality; truth; that an unsigned file is fake | cheap with open tools; validators disagree | C2PA trust list + device/app certificate issuers | revocation not enforced; competing timestamps ([ePrint 2026/804](https://eprint.iacr.org/2026/804)); Nikon revocation ([DCW](https://www.digitalcameraworld.com/photography/photojournalism/nikon-revokes-all-c2pa-image-authenticity-certificates-after-major-vulnerability-exposed)) |
| Watermarks (SynthID, TrustMark) | a specific embedder probably marked this | time; human origin; absence = human | SynthID detection gated by Google; TrustMark open | embedder | removal tooling arms race ([C2PA issue #128](https://github.com/c2pa-org/specifications/issues/128)) |
| Device attestation | genuine device/app produced the key or signature | scene reality (recapture) | cheap if roots are published | Google / Apple / OEM roots | leaked keybox, Hirudo ([Promon](https://promon.io/security-news/watching-the-apps-we-protect-how-we-found-hirudo-by-accident)); Chimera ([USENIX 25](https://www.usenix.org/system/files/usenixsecurity25-park.pdf)) |
| RFC 3161 / qualified TSA | hash existed by genTime (to seconds) | author; truth | cheap, offline with the chain | TSA key and clock | no incident found; certificate expiry decay |
| OpenTimestamps (Bitcoin) | hash existed by block time (±~2 h, plus hours of latency) | author; truth; fine ordering | free to stamp; verify with block headers; anyone | Bitcoin proof of work | calendar unavailability ([arXiv 2606.10625](https://arxiv.org/pdf/2606.10625)) |
| Ethereum anchoring | hash existed by block time (seconds) | author; truth | ~23k gas per anchor; L2s cheaper ([MDPI](https://www.mdpi.com/2076-3417/15/23/12722)) | Ethereum consensus | none found |
| CT / Rekor / tiled logs | entry is in an append-only log; no silent rewrite | entry truth; prompt logging | cheap, static tiles; anyone with checkpoints | log operator + witnesses/monitors | none found this session |
| Wayback / archive.today | operator says it saw X at T | anything without trusting the operator | free to view; unverifiable | archive operator | IA breach Oct 2024 ([BleepingComputer](https://www.bleepingcomputer.com/news/security/internet-archive-hacked-data-breach-impacts-31-million-users/)); archive.today DDoS ([Cybernews](https://cybernews.com/security/archive-today-launches-ddos-directing-visitors-to-attack-blog/)) |
| Signed WACZ (Webrecorder/Perma) | the archive signed the capture; TSA time | cloaking at capture | cheap; open verifier | archive's domain cert + TSA | niche adoption |
| Perceptual hash DBs | similar to a known item | time; origin; exactness | needs DB access (gated) | DB operator | PhotoDNA/NeuralHash collisions ([USENIX 26](https://www.usenix.org/conference/usenixsecurity26/presentation/leblanc-albarel)) |
| AI detectors | statistical likelihood of synthesis | anything definitive | cheap per call; opaque | vendor model | ~45–50% AUC drop in the wild ([Deepfake-Eval-2024](https://arxiv.org/abs/2503.02857v3)) |

### Inferences
- **"Material provably older than the claim weighs most."** Only systems in the "existed by T" class can establish this: TSA, OTS, Ethereum, and transparency logs with anchored checkpoints. An archive capture qualifies only to the extent the archive is trusted. Signatures and C2PA *alone* cannot, because their times are self-asserted unless TSA-countersigned. Newscash should require an *independent* time proof for any item it treats as "older."
- **"An earliest copy needs an independent archive timestamp."**
  - Concrete minimum: a third-party capture (IA, archive.today, Perma or a national library), *plus* newscash's own signed WACZ with an RFC 3161 token, *plus* an OTS anchor of the hash.
  - This yields three partly independent trust roots: an archive operator, a TSA, and Bitcoin.
  - Record the precision of each (seconds for TSA; hours for OTS) so that "older than the claim" comparisons respect error bars.
- **Revocation is retroactive. Verdicts should store the evidence-of-validity snapshot** (certificate chains, CRLs, trust-list version, validator version) and be re-checked on revocation events. The Nikon and Hirudo cases show that "valid yesterday" can become "known-compromised" later.
- **The cheapest trust-minimised architecture for newscash's own record:**
  1. Keep verdicts in a tiled Merkle log (Tessera-style static tiles).
  2. Have checkpoints co-signed by independent witnesses.
  3. Anchor checkpoint hashes daily via OpenTimestamps, and optionally on an Ethereum L2 for finer precision.
  4. RFC 3161-stamp each checkpoint for legal-grade seconds-precision time.
  5. Anyone can then verify inclusion and "no later than" without trusting newscash.

### Gaps
- No quantified cost comparison of commercial qualified TSA pricing in 2026 (per-token fees); not retrieved.
- No 2026 source on independent witness networks for logs.
- Several adoption figures (C2PA members, platform display support) are only from secondary sources and UNVERIFIED.
