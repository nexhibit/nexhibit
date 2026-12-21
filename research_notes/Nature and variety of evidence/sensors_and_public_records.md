# Independent observation systems and public records as evidence for news claims

*Research date: 2026-11-22. Method: web search only. Both direct page fetches tried (Al Jazeera, Space.com) returned HTTP 403, so every finding below comes from search-result snippets and summaries of the cited pages, not from full-page reads. Dates in brackets are publication dates where known. "UNVERIFIED" marks claims that come from background knowledge or that were not confirmed by a source in this session.*

---

## 1. Satellite imagery (Sentinel/Copernicus, Landsat, Planet, Maxar/Vantor, NASA FIRMS, SAR)

### Takeaway
Free government constellations (Sentinel, Landsat, FIRMS) are the only satellite layer that anyone can reliably query and recheck. They cannot be withheld by a vendor, but they are coarse and revisit slowly. Commercial very-high-resolution imagery (Planet, Vantor/Maxar) settles strike and damage claims best, but in 2025–2026 it was repeatedly delayed or withheld over active conflicts at US-government request. So commercial imagery is an operator-trust source that can be withdrawn.

### Cited Findings
**Free and open constellations**
- Sentinel data are "made available systematically and free of charge to all data users including the general public, scientific and commercial users". Access runs through the Copernicus Data Space Ecosystem, which offers discovery, visualisation, download and analysis. — [CDSE Sentinel-2 page](https://dataspace.copernicus.eu/explore-data/data-collections/sentinel-data/sentinel-2); [CDSE About](https://dataspace.copernicus.eu/about)
- CDSE APIs: OData/OpenSearch need an access token for all users. STAC and COG services are listed as free. Sentinel Hub APIs are also offered. — [CDSE FAQ](https://documentation.dataspace.copernicus.eu/FAQ.html); [CDSE STAC docs](https://documentation.dataspace.copernicus.eu/APIs/STAC.html)
- Sentinel-2C launched 5 Sept 2024. It transparently replaced Sentinel-2A between two consecutive orbits in January 2025. — [Copernicus: preliminary S2C dataset](https://sentinels.copernicus.eu/-/publication-of-preliminary-sentinel-2c-dataset); [CDSE S2C tandem reprocessing](https://dataspace.copernicus.eu/node/4118)
- Sentinel-2 revisit is about 5 days (2–3 days at mid-latitudes). This figure comes from a secondary guide; ESA's own page shows it only as a graphic. — [casrai guide](https://casrai.org/guides/sentinel-2); [ESA Sentiwiki S2 mission](https://sentiwiki.copernicus.eu/web/s2-mission)
- Sentinel-1 SAR (radar that sees through cloud and at night): Sentinel-1D reached orbit on 4 Nov 2025. Sentinel-1C was moved to a new orbital node, and "as of 24 June [2026] the Sentinel-1 constellation has re-established its nominal six-day interferometric repeat cycle", now provided by 1C and 1D. Sentinel-1A operations ended 29 June 2026. The new orbit pattern is offset by one day from the old A/B schedule. — [Copernicus: S1C/1D final orbital configuration](https://sentinels.copernicus.eu/-/sentinel-1c/1d-final-orbital-configuration-achieved); [CDSE: Sentinel-1 orbital reconfiguration dates](https://dataspace.copernicus.eu/node/3949); [Sentiwiki latest updates](https://sentiwiki.copernicus.eu/web/latest-copernicus-updates)
- (Older context, UNVERIFIED in this session) Sentinel-1B failed in Dec 2021. From then until Sentinel-1C entered service, only one S1 satellite was operating, which halved SAR revisit.
- NASA FIRMS (active fire and thermal anomaly detection) has three latency tiers:
  - NRT: MODIS and VIIRS fire data "within three hours of a satellite observation".
  - RT: 20–30 minutes.
  - URT ("ultra real-time"): within 60 s of acquisition, measured at about 25 s for MODIS and about 50 s for VIIRS. URT comes only from direct-readout ground stations in the US (Madison WI, Hampton VA, Mayagüez PR), so it covers only US and Canada. URT and RT data roll off within 6 hours as NRT arrives. EOSDIS has not adopted URT as a formal designation.
  — [NASA Earthdata: FIRMS URT data](https://www.earthdata.nasa.gov/learn/articles/firms-urt-data); [NASA Earthdata: data latency](https://www.earthdata.nasa.gov/learn/earth-observation-data-basics/data-latency); [FIRMS blog 2022-07-14](https://wiki.earthdata.nasa.gov/spaces/FIRMS/blog/2022/07/14/258343755/Wildfire+detection+in+the+US+and+Canada+within+a+minute+of+satellite+observation)
- During the 2026 commercial blackout, "some customers have resorted to free lower-resolution data from NASA, which isn't subject to the same restrictions." — [Bloomberg 2026-03-10, via search summary](https://www.bloomberg.com/news/articles/2026-03-10/planet-labs-extends-middle-east-satellite-imagery-delay-on-iran-risks)
- SAR also has non-strike uses. Global Fishing Watch's Nature study (published 3 Jan 2024) used Sentinel-1 SAR, Sentinel-2 optical imagery and machine learning against AIS. It found about 75% (72–76%) of industrial fishing vessels and about 21–30% of transport/energy vessel activity were not publicly tracked. — [Nature s41586-023-06825-8](https://www.nature.com/articles/s41586-023-06825-8.pdf); [ESA](https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-1/Sentinel-1_and_AI_reveal_75_of_fishing_vessels_not_tracked)

**Commercial restrictions (2023–2026)**
- Gaza: Planet imposed a 30-day delay on Gaza imagery during the war that began in Oct 2023, while still keeping extensive coverage. — [Al-Monitor 2026-03](https://www.al-monitor.com/originals/2026/03/us-satellite-firm-extends-middle-east-image-delay); [Bloomberg 2026-03-10](https://www.bloomberg.com/news/articles/2026-03-10/planet-labs-extends-middle-east-satellite-imagery-delay-on-iran-risks)
- Iran war, 2026, in three steps:
  - Planet first set a 96-hour delay on high-resolution Middle East imagery.
  - In March it extended the delay to two weeks, citing risk that the imagery could be used to target NATO members.
  - On 5 April 2026 it told customers the US government had "requested all satellite imagery providers voluntarily implement an indefinite withhold of imagery in the designated Area of Interest". Planet would withhold imagery back to 9 March and expected the policy to last until the conflict ends, with case-by-case release "for urgent, mission-critical requirements or in the public interest".
  — [Al Jazeera 2026-04-05](https://aljazeera.com/news/2026/4/5/us-satellite-firm-planet-labs-announces-blackout-on-war-on-iran-images); [Bloomberg 2026-03-10](https://www.bloomberg.com/news/articles/2026-03-10/planet-labs-extends-middle-east-satellite-imagery-delay-on-iran-risks); [Bloomberg graphics, "Where Did the Middle East Go?" 2026](https://www.bloomberg.com/graphics/2026-satellite-imagery-restrictions-iran/)
- Vantor (the former Maxar Intelligence; the rename date is UNVERIFIED) "for years has reserved the right to implement enhanced access controls during times of geopolitical conflict". A spokesperson said these controls currently apply to parts of the Middle East. — [Bloomberg 2026-03-10, via search summary](https://www.bloomberg.com/news/articles/2026-03-10/planet-labs-extends-middle-east-satellite-imagery-delay-on-iran-risks)
- An expert warned that Planet's withholding "probably will start a precedent". — [Space.com 2026](https://www.space.com/space-exploration/satellites/it-probably-will-start-a-precedent-why-satellite-companys-withholding-of-iran-imagery-has-this-expert-worried) (page fetch blocked; headline only)
- Ukraine, 2025: Maxar said on 7 March 2025 that "the US government has decided to temporarily suspend Ukrainian accounts in GEGD", the Global Enhanced GEOINT Delivery program of US-government-tasked commercial imagery. NGA confirmed the suspension "in accordance with the administration's directive on support to Ukraine". Other non-USG Maxar contracts were unaffected. Access was reported restored on 12 March 2025 (secondary, citing Militarnyi). — [Euromaidan Press 2025-03-08](https://euromaidanpress.com/2025/03/08/maxar-confirms-us-government-blocked-ukrainian-access-to-satellite-data/); [Arab News](https://arabnews.com/node/2592826/world); [Kyiv Independent](https://kyivindependent.com/nobot/maxar-technologies-restores-ukraines-access-to-high-resolution-satellite-imagery); [Ukrainska Pravda 2025-03-12](https://www.pravda.com.ua/eng/news/2025/03/12/7502459)

**Cases where imagery settled or shaped a story**
- Minab girls' school strike, Iran (March 2026):
  - Bellingcat geolocated the footage by matching buildings, trees and power poles to satellite imagery.
  - It dated the footage from shadow angles and concluded the strike came in two waves about an hour apart.
  - Bellingcat, NYT, AP and CNN, analysing satellite images, verified video and US statements on force positioning, concluded the US likely carried out the attack. This contradicted an official claim that Iran did it.
  — [Bellingcat "Two Waves of Bombing"](https://www.bellingcat.com/?p=51936); [AP via Washington Times 2026-03-09](https://m.washingtontimes.com/news/2026/mar/9/probe-suggests-us-struck-iranian-school-killing-165/); [PolitiFact 2026-03-11](https://www.politifact.com/article/2026/mar/11/trump-iran-school-strike/)
- Bellingcat checked UAE government statements on Iranian strikes against video, satellite imagery and flight tracking. It identified strikes the UAE "systematically downplayed, mischaracterised, or simply refused to acknowledge". It also released an open-source damage-detection map built on Sentinel imagery so that claims of untouched areas could be checked independently. This is a direct response to the commercial blackout. — [Bellingcat Telegram feed / article, April 2026](https://t.me/s/bellingcatfeed); [Bellingcat 2026-11-05, online maps of targeted US bases](https://bellingcat.com/news/2026/11/05/how-online-maps-lay-bare-the-us-military-bases-targeted-by-iran)
- Al-Ahli Arab Hospital, Gaza (17 Oct 2023), a case where early claims misled:
  - A NYT visual investigation used video and satellite imagery to triangulate a projectile fired from near Nahal Oz. It found the key video did "not show what caused the blast", undercutting the Israeli government's main evidence.
  - AP's analysis of more than a dozen videos concluded the likeliest cause was a rocket from inside Gaza that "came apart in midair".
  - HRW found evidence of a rocket-propelled munition of the type used by Palestinian armed groups but said more investigation was needed.
  - Post-event satellite photos showed limited structural damage. This was used to argue against a large airstrike.
  — [Yahoo/NYT summary](https://news.yahoo.com/key-video-gaza-hospital-bombing-121510287.html); [AP via ADN 2023-10-21](https://www.adn.com/nation-world/2023/10/21/ap-visual-analysis-rocket-from-gaza-appeared-to-go-astray-likely-caused-deadly-hospital-explosion/); [HRW 2023-11-26](https://www.hrw.org/news/2023/11/26/gaza-findings-october-17-al-ahli-hospital-explosion); [NPR 2023-10-18](https://www.npr.org/2023/10/18/1206795861). (UNVERIFIED in this session: NYT's 23 Oct 2023 editors' note admitting over-reliance on Hamas claims in its initial headline.)

### Inferences
- For newscash, imagery evidence should record which product (sensor, resolution, acquisition time) and who can re-fetch it. A Sentinel-2 tile ID is re-checkable by any agent. A Planet or Vantor scene is checkable only by subscribers, and may later become unavailable.
- Verdicts built on imagery should expire or be flagged for re-check when a commercial withhold lifts. Withheld imagery dating back to 9 March 2026 may later be released and settle open claims.
- Absence of commercial imagery is not evidence of absence. During withholds, agents should fall back to Sentinel-1 SAR (cloud and night), Sentinel-2 or Landsat optical, and FIRMS thermal detections, and accept coarser conclusions such as "fire or scar present" rather than "building X destroyed".
- FIRMS confirms "a thermal anomaly at about 375 m to 1 km resolution at time T". It cannot tell a strike from a crop fire or say who caused it.

### Gaps
- Landsat 8/9 revisit and latency, USGS EarthExplorer API terms: not searched (background: 16-day revisit per satellite, about 8 days combined; free; UNVERIFIED).
- Whether the 2026 Middle East withhold has been lifted as of Nov 2026: not found.
- Chinese and other non-US commercial providers (e.g. MizarVision, Chang Guang) filling the gap during US withholds: not found.
- Documented cases of manipulated or doctored satellite images, for example the 2014 MH17 Russian MoD imagery that Bellingcat showed was altered (UNVERIFIED in this session).

---

## 2. Seismic and infrasound networks (USGS, EMSC, IRIS/EarthScope, CTBTO)

### Takeaway
Public seismic catalogs (USGS ComCat, EMSC, FDSN services) are fast (minutes) and machine-queryable. They are good at refuting "secret nuclear test" or "massive explosion" claims, because natural quakes have recognisable waveforms. The CTBTO's International Monitoring System (IMS) is the most sensitive network for explosions, but its raw data are contract-restricted and cannot be redistributed. Its findings reach the public only through CTBTO statements or academic papers.

### Cited Findings
- USGS posting speed:
  - California earthquakes: about 2.5 minutes on average.
  - US earthquakes outside California: typically within 8 minutes.
  - Earthquakes outside the US: about 20 minutes on average.
  - NEIC publishes reviewed solutions, typically about 15 minutes after an event (2014 staff reply).
  - Many non-US events are not reported until 15+ minutes after origin (2022 notice).
  — [USGS FAQ: how quickly is earthquake info posted](https://www.usgs.gov/faqs/how-quickly-earthquake-information-posted-usgs-website-and-sent-out-earthquake-notification); [USGS realtime-feed list 2014-07](https://geohazards.usgs.gov/pipermail/realtime-feed-users/2014-July/000015.html); [USGS realtime-feeds 2022-01](https://geohazards.usgs.gov/pipermail/realtime-feeds/2022-January/000028.html)
- USGS feed caches are 1 min (GeoJSON feeds of 7 days or less), 5 min (other feeds of 7 days or less) and 15 min (30-day feeds and searches). Since January 2022 the feeds and the FDSN Event Web Service are rate-limited and return HTTP 429. The catalog is ComCat. — [USGS realtime-feeds 2022-01](https://geohazards.usgs.gov/pipermail/realtime-feeds/2022-January/000028.html); [USGS ComCat](https://earthquake.usgs.gov/data/comcat/)
- CTBTO IMS data are "freely available" but only under a zero-cost contract, generally to organisations rather than individuals. The contract follows a policy approved by Member States, and CTBTO reviews each proposal for scientific viability. Raw data cannot be redistributed or published, though research results can be. A response takes about 2–4 weeks. — [CTBTO vDEC](https://www.ctbto.org/specials/vdec/); [CTBTO for researchers](https://www.ctbto.org/resources/for-researchers-experts)
- Semnan, Iran, 5 Oct 2024, where seismic data refuted a viral claim:
  - The event was a M4.5 earthquake about 50 km SW of Semnan; CTBTO reported M4.2.
  - "Secret nuclear test" posts appeared 17–27 minutes after the quake. Some reused seismograms from a different quake in Armenia the same day. One of the most widely shared posts came from an account tied to Russian-supported disinformation.
  - A Johns Hopkins-led study in *Seismica* concluded it was a natural fault-driven event. Experts noted the P and S waves typical of an earthquake.
  - A M5.1 quake near Semnan in June 2025, during the Israel–Iran war, drew the same speculation.
  — [JHU Hub 2025-02-04](https://hub.jhu.edu/2025/02/04/earthquake-nuclear-test-misinformation/); [Gizmodo](https://gizmodo.com/scientists-debunk-claim-that-irans-2024-earthquake-was-a-nuclear-weapons-test-2000558984); [Euronews 2024-10-09](https://www.euronews.com/2024/10/09/social-media-abuzz-with-claims-of-irans-secret-nuclear-test-after-44-magnitude-earthquake); [Logically Facts](https://logicallyfacts.com/en/article/earthquake-seismograph-or-nuclear-test-in-iran-amid-israel-war-experts-weigh-in); [Business Today 2025-06-21](https://www.businesstoday.in/world/middle-east/story/israel-iran-conflict-iran-hit-by-51-earthquake-near-missile-hub-prompts-speculation-of-underground-nuclear-testing-481308-2025-06-21)
- Beirut port explosion (4 Aug 2020, 15:08 UTC): IMS infrasound and seismic stations detected it, with infrasound observable more than 6,000 km away and stations at about 2,400, 2,460 and 5,100 km. — [CTBTO SnT2021 contributions](https://conferences.ctbto.org/event/7/contributions/815/contribution.pdf); [Vergoz poster](https://conferences.ctbto.org/event/7/contributions/800/attachments/437/1113/P1.1-401_Vergoz.pdf)
- Kakhovka dam (6 June 2023 local; 5 June UTC):
  - Ukraine's National Data Center combined Ukrainian and neighbouring seismic and infrasound stations and recorded a seismic event at 23:34:50 UTC.
  - Energy was estimated at 914 ± 170 kg TNT equivalent, consistent with a deliberate explosion.
  - One poster mis-dates the event as 5 May 2023.
  — [CTBTO SnT2025 Liashchuk poster](https://conferences.ctbto.org/event/30/contributions/5667/); [poster PDF](https://conferences.ctbto.org/event/30/contributions/5667/attachments/2811/6737/P2_2-351_Liashchuk.pdf). (UNVERIFIED in this session: NORSAR's same-day public statement of explosion signals.)
- CTBTO infrasound also detected the 2013 Chelyabinsk meteor. — [CTBTO news](https://ctbto.org/news-and-events/news/ctbto-infrasound-stations-detect-russian-meteorite-blast)

### Inferences
- Seismic catalogs suit "did a large explosion or quake happen at place X, time T?" verdicts. An agent can query USGS or EMSC FDSN endpoints. Absence of an event above a magnitude threshold in a well-instrumented region is strong evidence against claims of a very large blast. It is weak evidence against small or conventional strikes.
- Discrimination (earthquake vs. explosion) needs expert waveform analysis. Newscash should cite published analyses (CTBTO, NORSAR, academic) rather than have an agent infer it from raw catalog magnitudes.
- A viral claim can appear within 17 minutes, about the same time as USGS's own posting latency for non-US events. Early verdicts should be short-lived.

### Gaps
- EMSC "felt reports" and crowdsourced detection latency (EMSC claims of seconds-to-minutes via LastQuake): not searched.
- IRIS/EarthScope open waveform access terms after the 2023 IRIS–UNAVCO merger into EarthScope: not searched (UNVERIFIED).
- Whether any IMS-detected 2025–2026 Iran strike was publicly characterised: not found.

---

## 3. Flight and ship tracking (ADS-B, AIS) and GNSS interference

### Takeaway
ADS-B and AIS are self-reported broadcasts picked up by crowd-sourced receivers. They are fast (seconds), cheap and widely checkable, but the aircraft or ship controls what it transmits. In 2025–2026, GNSS jamming and spoofing became routine in the Baltic, Black Sea and Gulf, so positions are increasingly unreliable. Crowd-sourced ADS-B data was also good enough to contradict an official jamming claim (von der Leyen, Aug 2025). AIS gaps and spoofing are the signature of "dark" or shadow-fleet ships, and SAR imagery is the main independent cross-check.

### Cited Findings
**Aviation and ADS-B**
- The FAA's LADD program requires tracking vendors that use FAA data not to display data, including history, for listed aircraft. Under Source Blocking, the FAA does not pass the data to vendors at all. PIA gives a temporary ICAO address not linked to the registry. NBAA says hobbyist receiver networks "are not subject to blocking requests", and the FAA has said the programs are not a "silver bullet" and can be bypassed via ADS-B Exchange. — [NBAA: LADD](https://nbaa.org/aircraft-operations/security/privacy/limiting-aircraft-data-displayed-ladd/); [AOPA 2021-12](https://pilot-protection-services.aopa.org/news/2021/december/01/flight-tracking-and-privacy)
- ADS-B Exchange, the "unfiltered" network, was acquired by JETNET, which changed its ownership model. JETNET said it planned further acquisitions. The timing is reported inconsistently: background knowledge says January 2023 (UNVERIFIED), and one aviation site refers to an August 2025 asset integration. — [JETNET press release](https://www.jetnet.com/news/jetnet-acquires-ads-b-exchange.html); [RTL-SDR](https://www.rtl-sdr.com/ads-b-exchange-acquired-by-private-firm-jetnet/)
- OpenSky Network (research network):
  - The REST API gives live state vectors. Anonymous users get 10 s resolution and authenticated users 5 s. Authenticated users can retrieve data up to 1 hour in the past.
  - Historical data (state vectors, raw Mode S, ADS-C, MLAT, flights) is served via Trino for approved researchers.
  - Daily quotas are reported inconsistently: 100 or 400 anonymous, 4,000 registered, 8,000 for feeders (third-party sources).
  — [OpenSky REST API](https://openskynetwork.github.io/opensky-api/rest.html); [OpenSky Trino](https://openskynetwork.github.io/opensky-api/trino.html); [apis.io OpenSky](https://apis.io/providers/opensky/)
- Baltic GNSS interference:
  - Baltic states' report to ICAO: about 123,000 flights affected in the first four months of 2025. Foreign Policy attributes the figure to Sweden alone, so the attribution conflicts.
  - Swedish interference reports rose from 55 (2023) to 733 by September 2025.
  - Lithuania: spoofing rose from several hundred to more than 3,000 cases per month (June–August 2025), linked to Kaliningrad infrastructure.
  - Poland: 2,732 cases in January 2025. Estonia: 85% of flights affected.
  - Polish researchers saw a shift in 2025 from jamming to spoofing (falsifying signals).
  - Interference continued into March 2026.
  — [Foreign Policy 2025-10-27](https://foreignpolicy.com/2025/10/27/air-travel-safety-gps-spoofing-jamming-airplanes/); [Transportstyrelsen 2025](https://www.transportstyrelsen.se/sv/om-oss/pressrum/nyhetsarkiv/2025/kraftig-okning-av-gps-storningar-i-ostersjon/); [Euronews 2025-09-02](https://www.euronews.com/2025/09/02/what-can-europe-do-to-better-defend-against-gps-interference-from-russia); [Defense News 2025-07-02](https://www.defensenews.com/global/europe/2025/07/02/researchers-home-in-on-origins-of-russias-baltic-gps-jamming/); [LRT 2026-03-09](https://www.lrt.lt/en/news-in-english/19/2862230/gps-jamming-incidents-reported-by-pilots-continue-in-lithuania-regulator-says)
- Von der Leyen's flight to Plovdiv (31 Aug 2025), a case where ADS-B contradicted an official claim:
  - The Commission said "we can indeed confirm that there was GPS jamming", with suspected "blatant interference by Russia". The FT reported a landing with paper maps.
  - Flightradar24 published its ADS-B data. It showed interference on the 30 Aug Warsaw flight but no jamming on the 31 Aug Plovdiv leg, and it said the problem "wasn't GPS jamming directed at the aircraft".
  - On 4 Sept the Bulgarian government said it had no evidence of jamming affecting the aircraft as it landed.
  — [Flightradar24 blog](https://www.flightradar24.com/blog/aviation-explainer-series/ursula-von-der-leyen-gps-jamming/); [Al Jazeera 2025-09-01](https://www.aljazeera.com/news/2025/9/1/russia-suspected-of-jamming-navigation-on-eu-leaders-plane-above-bulgaria); [Irish Times 2025-09-01](https://www.irishtimes.com/world/europe/2025/09/01/what-is-gps-jamming-and-why-would-russia-target-flight-carrying-ursula-von-der-leyen)

**Maritime and AIS**
- Black Sea: AIS data showed ships "teleporting" inland or moving in perfect circles while actually hundreds of miles away. Interference surged in late 2024 and spring 2025, and Romanian and Bulgarian pilots reported GNSS problems in February 2025. One anomaly placed Black Sea ships about 12,000 km away in Peru. — [Spire](https://spire.com/blog/space-reconnaissance/gnss-interference-report-black-sea-romanian-airspace/); [Down To Earth](https://www.downtoearth.org.in/science-technology/when-gps-lies-at-sea-how-electronic-warfare-is-threatening-ships-and-their-crews); [Safety4Sea](https://safety4sea.com/black-sea-ais-anomaly-puts-ships-12000-km-away-in-peru/)
- Global Fishing Watch found four tankers broadcasting false positions in the Black Sea (Jan–May 2023). This was deliberate vessel-level AIS spoofing, as distinct from area jamming. — [Global Fishing Watch](https://globalfishingwatch.org/?p=36082)
- Kpler distinguishes the two: GNSS interference affects whole regions, while AIS spoofing is a vessel-level act, and the two can produce near-identical tracks. Windward (a vendor) claims the Black Sea accounted for about 30% of the GPS jamming it observed worldwide in a recent quarter, and flags GPS jamming as "breaking the AIS data compliance teams rely on". — [Kpler white paper](https://www.kpler.com/whitepapers/false-positions-at-sea-distinguishing-ais-spoofing-from-gnss-interference); [Windward blog](https://windward.ai/blog/gps-jamming-is-breaking-the-ais-data-compliance-teams-rely-on/)
- Lloyd's List Intelligence recorded a significant rise in AIS spoofing for identity manipulation in 2025. Spoofed tracks often mimic normal sailing, so they are hard to detect without specialised tools. — [Lloyd's List Intelligence](https://www.lloydslistintelligence.com/thought-leadership/blogs/the-secret-lives-of-the-shadow-fleet-ais-spoofing-vessel-identity-manipulation)
- Dark-ship scale: an ANU working paper (Fernández-Villaverde et al., 2025) estimates dark ships carried about 7.8 Mt of crude per month, about 43% of seaborne crude, in 2017–2023. It argues AIS alone cannot identify them. Follow the Money (via heise) found AIS signal failures among about 1,400 Russia-linked ships rose sharply after 2022. — [ANU Crawford WP 12/2025](https://crawford.anu.edu.au/sites/default/files/2025-02/12_2025_Fernandez-Villaverde_Li_Xu_Zanetti_p1_main_0.pdf); [heise](https://heise.de/-11109330)
- Academic detection: SeaSpoofFinder (arXiv 2602.16257, 2026) detects GNSS spoofing events from AIS and finds recurring Black Sea patterns. — [arXiv](https://arxiv.org/html/2602.16257v1)

### Inferences
- An ADS-B or AIS position is a claim by the transponder, not an observation. The independent elements are the fact of reception, the receiver location, signal metadata (NIC/NACp integrity fields, MLAT) and agreement across receivers. Newscash should store which network, how many receivers, and whether MLAT corroborates.
- Crowd networks (ADS-B Exchange, OpenSky) are harder for one state to censor than FAA-fed services that honour LADD. But ownership changes such as JETNET can change filtering policy, which is a commercial-withdrawal risk.
- The absence of an AIS track does not mean the ship is absent. It should trigger a SAR cross-check, for example with Global Fishing Watch's SAR detections.
- Official jamming claims are themselves checkable against crowd data, as the von der Leyen case shows. Verdicts should note when an official statement was later walked back.

### Gaps
- Flightradar24 and MarineTraffic API pricing and terms: not searched.
- Azerbaijan Airlines 8243 (Dec 2024): ADS-B evidence of GNSS interference over Grozny. Not searched (UNVERIFIED).
- Global Fishing Watch API terms (free for non-commercial use, per background knowledge; UNVERIFIED).
- Gulf and Strait of Hormuz GNSS interference statistics for the 2026 war: only vendor landing pages found.

---

## 4. Weather and environmental data (chronolocation, air quality, radiation)

### Takeaway
Weather and sun-position data are cheap, open tools for chronolocation, i.e. dating images and video. Bellingcat used shadow angles to date the Minab strike footage. Radiation monitoring shows how sensor networks can mislead: official Chernobyl-zone sensors spiked in Feb 2022, the cause is still disputed (soil disturbance vs. data tampering or interference), and independent volunteer networks (Safecast) only partly fill the gap.

### Cited Findings
- Bellingcat used shadow angles to date the Minab school-strike footage, together with satellite-matched geolocation. — [Bellingcat](https://www.bellingcat.com/?p=51936); [migflug summary](https://migflug.com/jetflights/fr/bellingcat-minab-school-strike-two-waves-tomahawk/)
- Chernobyl, Feb 2022, a case where radiation data misled:
  - After Russian forces occupied the zone, official sensor networks showed spikes.
  - The widely accepted explanation, military vehicles disturbing contaminated soil, was challenged by Wood & Beresford (2022), titled "Chornobyl radiation spikes are not due to military vehicles disturbing soil".
  - Security researcher Ruben Santamarta (Black Hat 2023) noted that spike clusters hit 7, 9 or 11 sensors simultaneously, sometimes miles apart, while nearer sensors showed nothing. He raised data manipulation or interference as a hypothesis.
  - IRSN's deputy director said they could find no coherent explanation.
  — [arXiv 2204.03157](https://arxiv.org/abs/2204.03157v1); [Salford news](https://www.salford.ac.uk/news/research-military-vehicles-disturbing-soil-did-not-cause-chornobyl-radiation-spike); [Santamarta BH-US-23](https://i.blackhat.com/BH-US-23/Presentations/US-23-Santamarta-Seeing-Through-The-Invisible.pdf); [Zetter, Zero Day](https://zetter-zeroday.com/radiation-spikes-at-chernobyl-a-mystery); [IEEE Spectrum](https://spectrum.ieee.org/ukraine-war-radiation)
- Safecast (volunteer, open-data radiation network) immediately searched for available data. Its own zone data came only after the troops left on 31 March 2022, published 3 May, and showed no elevated radiation. It later launched "bGeigies for Ukraine" and a joint Safecast/SaveDnipro real-time monitoring network in Ukraine. — [Safecast](https://safecast.org/?p=12712); [Safecast bGeigies for Ukraine](https://safecast.org/?p=12758); [Safecast/SaveDnipro](https://safecast.org/?p=13104); [Wikipedia: Safecast](https://en.wikipedia.org/wiki/Safecast)

### Inferences
- For radiation claims, newscash should require at least two independent networks (official EURDEP/IAEA plus volunteer Safecast, for example), because a single networked sensor system can be compromised or malfunction.
- Chronolocation evidence (sun azimuth, cloud cover, precipitation) is computable by any agent from open reanalysis or station data. It is a strong refuter ("the video shows rain, the station shows none") but rarely a sole confirmer.

### Gaps
- Specific weather archives and APIs (NOAA ISD/GHCN, ECMWF ERA5 via Copernicus Climate Data Store, Meteostat, Open-Meteo) and their latency: not searched. Background knowledge says they are all free, ERA5 has about a 5-day lag and stations about an hour (UNVERIFIED).
- Air-quality sensor networks (PurpleAir, OpenAQ, EEA) and known manipulation cases, such as Chinese monitoring-station tampering: not searched (UNVERIFIED).
- Zaporizhzhia NPP radiation monitoring (IAEA) during the 2022–2026 occupation: not searched.

---

## 5. Internet measurement (IODA, Cloudflare Radar, NetBlocks, BGP/DNS)

### Takeaway
Shutdown and outage claims are among the most machine-verifiable claims there are. IODA (academic; BGP, active probing and a network telescope) and Cloudflare Radar (commercial vantage point; free API, CC BY-NC) are queryable within minutes to hours. NetBlocks is fast but works mainly through press alerts. Iran's 2026 wartime blackouts were documented in near real time by all three, and they agreed with one another.

### Cited Findings
- IODA combines three signals:
  - BGP data from about 500 RouteViews and RIPE RIS monitors.
  - Trinocular-style ICMP active probing of IPv4 edge networks.
  - Passive unsolicited traffic to the UCSD and Merit ORION network telescopes, which is less useful in real time and more useful for retrospective confirmation.
  A related telescope detector (Chocolatine) reported a 90% true-positive and 2% false-positive rate. — [APNIC blog 2024-09-11](https://blog.apnic.net/2024/09/11/ioda-internet-outage-detection-and-analysis/); [CAIDA IODA](https://www.caida.org/projects/ioda/)
- Cloudflare Radar: the API is free "for academics, technology professionals, and other web enthusiasts" and needs an API token. API data and downloads are CC BY-NC 4.0, while embeds and graphs are CC BY 4.0. The Radar Outage Center is an archive of observed disruptions recording location, ASN, type and start/end times. — [Cloudflare Radar docs](https://developers.cloudflare.com/radar/); [Radar About](https://radar.cloudflare.com/about); [Outage Center launch](https://blog.cloudflare.com/announcing-cloudflare-radar-outage-center/); [Outage docs](https://developers.cloudflare.com/radar/investigate/outages)
- Iran 2026, a case where measurement confirmed the claims:
  - The protest shutdown from 8 January drove traffic to effectively zero on Cloudflare Radar, and IODA active probing showed it first.
  - The second shutdown began 28 February with the strikes. NetBlocks put connectivity at about 1% of normal, and IODA active probing fell to about 3% without recovering.
  - NetBlocks said the public had been cut off for 70% of 2026 to date.
  - Cloudflare saw partial restoration from about 11:00 UTC on 26 May, 87 days after the second shutdown began, mostly in Tehran. It attributed earlier April rises to allowlisting and paid "Internet Pro" tiered access.
  — [Cloudflare blog, May 2026](https://blog.cloudflare.com/iran-internet-partially-restored-may-2026/); [Cloudflare Q1 2026 disruption summary](https://blog.cloudflare.com/q1-2026-internet-disruption-summary/); [IODA report: tiered internet in Iran](https://ioda.inetintel.cc.gatech.edu/reports/from-war-to-sovereignty-the-normalization-of-tiered-internet-in-iran/); [IODA comparative 2019–2026](https://ioda.inetintel.cc.gatech.edu/reports/a-comparative-look-at-internet-shutdowns-in-iran-2019-2022-2026-and-2026/); [The Register 2026-03-02](https://www.theregister.com/2026/03/02/iran_internet_blackout/); [Al Jazeera 2026-04-05](https://www.aljazeera.com/news/2026/4/5/frustration-grows-as-irans-wartime-internet-shutdown-breaks-grim-record); [IPinfo](https://ipinfo.io/blog/measuring-iran-internet-collapse-2026); [arXiv 2603.28753](https://arxiv.org/html/2603.28753v1)

### Inferences
- Shutdown verdicts can be multi-sourced: IODA (academic, open), Cloudflare (commercial, single vantage point but huge) and NetBlocks (alerts). Agreement across methodologically different sources makes a verdict durable.
- "Tiered" or allowlisted internet (Iran's "Internet Pro") makes "is the internet down?" ambiguous. Verdicts should state the metric, such as traffic share, BGP-visible prefixes or probe responsiveness, not a yes/no.
- State interference here is the event being measured, not a threat to the measurement, because the vantage points sit outside the censoring state. The commercial-withdrawal risk is Cloudflare's NC licence and API terms.

### Gaps
- NetBlocks methodology and data access: NetBlocks is not open data, and its claims cannot be independently queried. Not confirmed by a source this session.
- DNS and BGP raw sources (RIPE RIS, RouteViews, RIPE Atlas, OONI for censorship tests): only mentioned via IODA. OONI was not searched.
- Spoofing risk to outage measurement, e.g. deliberate BGP hijacks that make outages look like censorship: not researched.

---

## 6. Public records and registries

### Takeaway
Registries prove that a filing was made, not that its contents are true. UK Companies House is the clearest example: for decades it accepted unverified data, and mandatory ID verification began only on 18 Nov 2025. Court records are authoritative but paywalled in the US (PACER), and free mirrors (CourtListener/RECAP) are incomplete. Official statistics and web pages can be politically disrupted. In 2025 the US BLS commissioner was fired over a jobs report, a shutdown permanently erased some October 2025 data, and thousands of federal pages were removed. Third-party archives (Wayback Machine, End of Term) are the main defence.

### Cited Findings
**Company registries**
- Companies House historically did not verify submitted details. Experts estimated as much as 20% of officer data may be false. HooYu found about 800 of 6,700 disqualified directorships still apparently active. Kevin Brewer created companies with false data to demonstrate the flaw and was described as the "first ever" successful prosecution for false company information. Investigator Graham Barrow tracked a central London address whose registrations went from 34 to 252 companies in a day. — [Which?](https://www.which.co.uk/news/article/getting-companies-house-in-order-the-rise-of-fraud-on-the-uks-company-register-aAWfV5U6IpnD); [Accountancy Age 2019-06-04](https://www.accountancyage.com/2019/06/04/icaew-companies-house-data-a-gaping-hole-in-aml-defences/?amp=1); [Tax Research UK PDF 2018](https://www.taxresearch.org.uk/Blog/wp-content/uploads/2018/04/blog-post-companies-house-is-a-national-disgrace.pdf); [inkl/Guardian](https://www.inkl.com/news/fakers-fast-sign-ups-and-fraud-the-crisis-at-the-uk-s-companies-house)
- City AM found hundreds of "erroneous" filings giving misinformation on big firms. — [City AM](https://cityam.com/?p=2130338)
- Reform under the Economic Crime and Corporate Transparency Act 2023:
  - ID verification for directors, PSCs and LLP members became mandatory on 18 Nov 2025, phased in over 12 months.
  - More than 1 million people verified early.
  - Between March 2024 and March 2025, Companies House queried and removed false or misleading information affecting 100,400 companies and rejected more than 10,200 suspicious applications.
  - Restrictions on who can file are due towards the end of 2026.
  — [GOV.UK: notice served on bogus directors](https://www.gov.uk/government/news/notice-served-on-bogus-directors-as-companies-house-changes-come-into-force); [GOV.UK: one million verify](https://www.gov.uk/government/news/one-million-people-verify-identity-early-ahead-of-companies-house-changes); [Companies House blog 2025-10-08](https://companieshouse.blog.gov.uk/2025/10/08/then-and-now-the-impact-of-the-economic-crime-and-corporate-transparency-act-on-companies-house); [Companies House blog 2026-01-22](https://companieshouse.blog.gov.uk/2026/01/22/becoming-the-trusted-guardian-of-corporate-transparency/); [CMS](https://cms.law/en/gbr/publication/regulation-nation/companies-house)
- "Corporate cuckooing" (hijacking real companies by filing false changes) highlighted remaining flaws (ICAEW, Oct 2024). TaxPolicy.org.uk reported a Companies House security vulnerability exposing directors' addresses in March 2026. — [ICAEW 2024-10](https://icaew.com/insights/viewpoints-on-the-news/2024/oct-2024/corporate-cuckooing-highlights-flaws-in-companies-house-reform); [TaxPolicy.org.uk 2026-03-13](https://taxpolicy.org.uk/2026/03/13/companies-house-security-vulnerability-directors-addresses/)
- OpenCorporates offers self-serve API plans and bulk data under commercial pricing. Third-party figures (unverified) put plans at about £2,250 to £12,000 per year. Free access is reportedly offered for journalism, NGOs and academia with attribution (UNVERIFIED against OpenCorporates' terms). Bellingcat publishes a beginner's guide to its API. — [OpenCorporates pricing](https://opencorporates.com/pricing/); [Zephira 2026](https://zephira.ai/opencorporates-pricing-explained-2026-plans-api-limits-licensing-and-what-it-means-in-production/); [Bellingcat guide 2023-08-24](https://bellingcat.com/resources/2023/08/24/following-the-money-a-beginners-guide-to-using-the-opencorporates-api)

**Court records**
- PACER charges $0.10 per page, totalling about $150M a year (secondary). Law libraries in July 2026 were preparing for anticipated PACER fee increases. EFF argued in June 2026 that "court records should be free". — [UNC Law Library 2026-07](https://library.law.unc.edu/2026/07/pacer-alternatives-and-cost-cutting-strategies-in-anticipation-of-fee-increases/); [EFF 2026-06](https://www.eff.org/deeplinks/2026/06/court-records-should-be-free); [Free Law Project PACER facts](https://free.law/pacer-facts/)
- CourtListener and RECAP:
  - From 7 May 2026, any CourtListener account holder gets full API access, including PACER-related APIs that previously needed special permission.
  - Commercial use is charged.
  - A Semantic Search API launched in Nov 2025.
  - The RECAP archive contains only documents that users have already bought and uploaded, so it is not a full PACER substitute.
  - Documents obtained under fee waivers have had to be deleted from RECAP.
  — [Free Law Project 2026-05-07](https://free.law/2026/05/07/api-included-in-memberships/); [CourtListener API help](https://courtlistener.com/help/api/); [RECAP coverage](https://courtlistener.com/help/coverage/recap/); [Techdirt](https://www.techdirt.com/tag/recap/)

**Official statistics**
- On 1 Aug 2025, Trump fired BLS Commissioner Erika McEntarfer after a report of +73k July jobs with large downward revisions to May and June. He called it "RIGGED" without offering evidence. Analysts noted that revisions are routine, though these were larger than normal. Former commissioners called it an attack on statistical integrity. BLS had also scaled back CPI data collection because of staffing and budget pressure. — [Axios 2025-08-01](https://www.axios.com/2025/08/01/trump-jobs-labor-statistics); [CSMonitor 2025-08-05](https://www.csmonitor.com/Business/2025/0805/labor-statistics-trump-economic-data); [Bloomberg Law](https://news.bloomberglaw.com/business-and-practice/trump-says-hell-fire-labor-statistics-head-after-weak-jobs-data)
- The 43-day shutdown in Oct–Nov 2025 meant BLS cancelled the October 2025 jobs report. October payrolls were folded into the 16 Dec release, but the October unemployment rate "will never be known". BLS issued no October 2025 CPI release, published no October indexes for most series, and used imputation. — [BLS CPI shutdown FAQ](https://www.bls.gov/cpi/additional-resources/2025-federal-government-shutdown-impact-cpi-faq.htm); [Bloomberg 2025-11-19](https://www.bloomberg.com/news/articles/2025-11-19/bls-cancels-october-jobs-report-couldn-t-collect-household-data); [Axios 2025-11-13](https://www.axios.com/2025/11/13/government-shutdown-bls-report); [PBS](https://www.pbs.org/newshour/economy/labor-department-wont-release-full-october-jobs-report-due-to-43-day-shutdown)

**Archived official pages**
- An NYT analysis found more than 8,000 pages across more than a dozen US government websites taken down early in 2025. Six weeks in, the Internet Archive had catalogued about 73,000 pre-inauguration .gov pages that had been expunged. The End of Term archive (Internet Archive, Stanford, Common Crawl, UNT, Webrecorder) captured more than 500 TB from .gov for the 2025 transition. Mark Graham said link-crawling misses content behind interactive features and "material that should have been included gets missed". — [NPR 2025-03-23](https://www.npr.org/2025/03/23/nx-s1-5326573/internet-archive-wayback-machine-trump); [Internet Archive blog 2026-08-24](https://blog.archive.org/2026/08/24/archiving-democracy-how-the-u-s-end-of-term-web-archive-preserves-government-history/); [IEEE Spectrum](https://spectrum.ieee.org/internet-archive-saving-us-data); [MuckRock 2025-02-04](https://muckrock.com/news/archives/2025/feb/04/the-fight-to-preserve-federal-government-data)
- Harvard Law Library Innovation Lab archived data.gov datasets from 2024–2025. — [Lewis & Clark Law Library guide](https://lawlib.lclark.edu/blog/Where-to-Find-Removed-Federal-Websites-and-Data)

### Inferences
- Registry evidence should be stored as "entity X filed statement Y on date Z", never as "Y is true". UK filings before the Nov 2025 ID checks warrant extra scepticism about officer identity.
- Official statistics prove what the agency published, not ground truth. Gaps such as the October 2025 CPI and unemployment rate are permanent holes, so verdicts must not interpolate them.
- For claims about what a government said or changed, archived snapshots with timestamps (Wayback, End of Term) are the evidence. The live page is not, because it can be silently edited or removed.

### Gaps
- Land and property registries (HM Land Registry API and price-paid data, US county recorders, cadastre access in other countries): not searched.
- EU court records (EUR-Lex/CURIA, e-Justice portal, ECLI, national systems): not searched.
- Official gazettes and parliamentary records (US Federal Register API and govinfo, UK Hansard API, legislation.gov.uk, EU Official Journal): not searched. They are known to be free and machine-readable (UNVERIFIED in this session).
- Government press releases as evidence: no case studies collected.
- Manipulation of official statistics outside the US (e.g. Argentina INDEC 2007–2015, China's 2023 youth-unemployment suspension): not searched (UNVERIFIED).

---

## 7. Financial and market data (EDGAR, ESMA/ESAP, prices as "who knew what when")

### Takeaway
SEC EDGAR is a model evidence source: free, keyless JSON APIs updated within about a second of dissemination, with immutable accession numbers. But a filing proves only that someone filed it: fake filings have been used to move prices. The EU equivalent (ESAP) opens to the public only in July 2027. Timestamped market and prediction-market data can show that information was known before its public release. Polymarket wallets profiting minutes to hours before the Feb 2026 Iran strikes and the April ceasefire are the 2026 showcase, though no charges have been confirmed.

### Cited Findings
- EDGAR data.sec.gov APIs (submissions, XBRL companyconcept, companyfacts, frames):
  - Free, with no authentication or API key.
  - Fair access: at most 10 requests per second per user across all machines, or a temporary IP block. A declared User-Agent is expected (UNVERIFIED detail).
  - The submissions API is updated "typically within a second of dissemination" and the XBRL APIs within about a minute. Bulk ZIPs are rebuilt nightly.
  — [SEC EDGAR API documentation](https://www.sec.gov/edgar/sec-api-documentation); [SEC Accessing EDGAR Data](https://www.sec.gov/os/accessing-edgar-data); [SEC rate control announcement](https://www.sec.gov/oit/announcement/new-rate-control-limits)
- Fake filings via EDGAR:
  - Fitbit (2016): Robert Murray filed a fake tender offer via EDGAR in the name of the non-existent ABM Capital after buying options. He pled guilty on 7 Nov 2017 and was sentenced to 2 years.
  - Textron (2022): a phony $60.50 offer caused a price spike and trading halt. SEC officials thwarted the defendant's attempt to complete an EDGAR filing.
  - BlueLinx (2020 conduct, charged 2022): false EDGAR documents backed a fake tender offer.
  — [SEC PR 2017-107](https://www.sec.gov/news/press-release/2017-107); [SEC LR 23836](https://www.sec.gov/litigation/litreleases/2017/lr23836.htm); [SEC LR 24204 (2018)](https://www.sec.gov/litigation/litreleases/2018/lr24204.htm); [SEC PR 2022-58](https://www.sec.gov/news/press-release/2022-58); [SEC LR 25478](https://www.sec.gov/litigation/litreleases/2022/lr25478.htm)
- ESMA's European Single Access Point: phase 1 data collection from national bodies began 10 July 2026. ESAP becomes fully operational and publicly accessible by 10 July 2027. No public EU-wide filing API exists in 2026. — [ESMA news](https://www.esma.europa.eu/press-news/esma-news/esma-launches-data-collection-under-first-phase-esap); [ESMA ESAP page](https://www.esma.europa.eu/esmas-activities/data/european-single-access-point-esap); [Cyprus Mail 2026-07-14](https://cyprus-mail.com/2026/07/14/new-eu-financial-platform-moves-closer-to-its-2027-launch-date)
- Prediction markets as evidence of prior knowledge:
  - Bubblemaps found six fresh Polymarket accounts netted about $1M betting on a US strike on Iran by 28 Feb 2026. Most were funded within 24 hours of the strike. One ("Magamyman") reportedly made $515k, with its first trade 71 minutes before the news broke.
  - About $529M was traded on bets tied to the bombing.
  - More than 50 new wallets, by one Dune analysis, made large "Yes" bets on the April 2026 ceasefire hours before its announcement. Dune itself cautioned this may not reflect inside information.
  - Bloomberg reported a "$143 million insider problem".
  - NYT reportedly found 80+ suspicious accounts (via a quote from Rep. Levin).
  - Polymarket updated its rules. No formal charges were found.
  — [The Block](https://www.theblock.co/post/391650/fresh-accounts-netted-1-million-on-polymarket-hours-before-us-airstrikes-on-iran-bubblemaps); [TechCrunch 2026-03-01](https://techcrunch.com/2026/03/01/polymarket-saw-529m-traded-on-bets-tied-to-bombing-of-iran/); [Al Jazeera 2026-03-25](https://www.aljazeera.com/economy/2026/3/25/large-polymarket-wall-street-bets-on-trumps-war-news-under-scrutiny); [Bloomberg 2026-03-29](https://www.bloomberg.com/news/articles/2026-03-29/event-wagers-face-143-million-insider-problem-as-war-bets-boom); [Harvard Corp Gov Forum 2026-03-25](https://corpgov.law.harvard.edu/2026/03/25/from-iran-to-taylor-swift-informed-trading-in-prediction-markets/embed/); [Decrypt](https://decrypt.co/363656/potential-insiders-600k-predicting-us-iran-ceasefire-polymarket-bubblemaps)

### Inferences
- EDGAR accession numbers and acceptance timestamps are ideal newscash evidence pointers: stable, free and re-fetchable by any agent. Verdicts should still check that the filer is the real issuer, given the Fitbit and BlueLinx cases.
- On-chain prediction-market trades have public, immutable timestamps, which makes them unusually strong "someone knew by T" evidence. But they show informed trading, not who knew. Sharp moves can also come from public OSINT, such as the flight tracking and airspace closures that preceded the strikes.
- Price data from exchanges is usually licensed and not freely redistributable (UNVERIFIED), so it is less checkable by anyone than on-chain data.

### Gaps
- Whether the 2024 hijack of the SEC's X account (false Bitcoin-ETF approval) remains the canonical "official channel spoofed" market case: not searched (UNVERIFIED).
- Free sources of historical intraday equity prices and their licensing: not searched.
- National EU filing systems before ESAP (e.g. UK FCA NSM, Germany's Unternehmensregister): not searched.

---

## 8. Synthesis: what anyone can check, what needs trust in an operator, and what states or companies can withdraw

### Takeaway
The sources sort into four tiers.
- **Open, machine-queryable, re-checkable by anyone:** Sentinel, Landsat, FIRMS, USGS/EMSC seismic catalogs, EDGAR, CourtListener (partial), Cloudflare Radar and IODA, Wayback Machine, on-chain markets.
- **Open but self-reported, so spoofable at source:** ADS-B, AIS, company registries, official statistics and press releases.
- **Operator-trust and restricted:** Planet and Vantor imagery, CTBTO IMS raw data, NetBlocks, Flightradar24 and MarineTraffic premium data, PACER behind fees, vendor maritime analytics (Windward, Kpler, Lloyd's).
- **Most exposed to state interference or commercial withdrawal:** US commercial imagery (withheld at US-government request in 2025 and 2026), US federal statistics and web pages (firing, shutdown, deletions), FAA-fed flight data (LADD), and anything inside a censoring state's networks.

### Cited Findings
- Commercial imagery was withdrawn at government request: Planet's indefinite withhold from 5 Apr 2026, and the NGA suspension of Ukrainian GEGD accounts in Mar 2025. — [Al Jazeera 2026-04-05](https://aljazeera.com/news/2026/4/5/us-satellite-firm-planet-labs-announces-blackout-on-war-on-iran-images); [Euromaidan Press 2025-03-08](https://euromaidanpress.com/2025/03/08/maxar-confirms-us-government-blocked-ukrainian-access-to-satellite-data/)
- Free government data was the fallback during the blackout (NASA lower-resolution data; Bellingcat's Sentinel damage map). — [Bloomberg 2026-03-10](https://www.bloomberg.com/news/articles/2026-03-10/planet-labs-extends-middle-east-satellite-imagery-delay-on-iran-risks); [Bellingcat feed](https://t.me/s/bellingcatfeed)
- Restricted scientific data: CTBTO IMS raw data cannot be redistributed. — [CTBTO vDEC](https://www.ctbto.org/specials/vdec/)
- Self-reported data spoofed at source: AIS spoofing and dark fleets; GNSS spoofing of aircraft in the Baltic. — [Lloyd's List Intelligence](https://www.lloydslistintelligence.com/thought-leadership/blogs/the-secret-lives-of-the-shadow-fleet-ais-spoofing-vessel-identity-manipulation); [Defense News 2025-07-02](https://www.defensenews.com/global/europe/2025/07/02/researchers-home-in-on-origins-of-russias-baltic-gps-jamming/)
- Registries accepted false data until 2025 reform. — [Companies House blog 2025-10-08](https://companieshouse.blog.gov.uk/2025/10/08/then-and-now-the-impact-of-the-economic-crime-and-corporate-transparency-act-on-companies-house)
- Statistical and web continuity was disrupted politically. — [BLS FAQ](https://www.bls.gov/cpi/additional-resources/2025-federal-government-shutdown-impact-cpi-faq.htm); [NPR 2025-03-23](https://www.npr.org/2025/03/23/nx-s1-5326573/internet-archive-wayback-machine-trump)
- Crowd data contradicted an official claim (von der Leyen jamming). — [Flightradar24](https://www.flightradar24.com/blog/aviation-explainer-series/ursula-von-der-leyen-gps-jamming/)
- Open seismic and academic analysis refuted a viral claim (Semnan "nuclear test"). — [JHU Hub](https://hub.jhu.edu/2025/02/04/earthquake-nuclear-test-misinformation/)

Summary matrix (latency and access figures from the findings above; ratings are inference):

| Source | Proves | Latency | Access | Main failure mode | Checkable by anyone? |
|---|---|---|---|---|---|
| Sentinel-1/2, Landsat | Large-scale change, fire scars, ships (SAR) | Hours to days; 5-day (S2) and 6-day repeat (S1) | Free, API, token | Coarse; cloud (optical); revisit gaps | Yes |
| NASA FIRMS | Thermal anomaly at time T | <3 h NRT; seconds (URT, US/Canada only) | Free, API | Can't attribute cause | Yes |
| Planet / Vantor | Building-level damage | Same day, unless withheld | Paid; withholds 2023–26 | Government-requested blackout | No (subscribers) |
| USGS / EMSC seismic | Event time, location, magnitude | 2.5–20 min | Free, FDSN API, rate-limited | Small blasts undetected; needs expert discrimination | Yes |
| CTBTO IMS | Explosion detection (infrasound, seismic, radionuclide) | Internal fast; public via statements or papers | Contract only, no redistribution | Political release control | No |
| ADS-B (OpenSky, ADSBx, FR24) | Aircraft broadcast position and time | Seconds | Free to freemium; research API | GNSS spoofing; LADD/PIA; ownership changes | Partly |
| AIS (MarineTraffic, GFW) | Ship broadcast position and identity | Minutes | Freemium; GFW open | Spoofing, going dark, identity swaps | Partly; needs SAR cross-check |
| IODA / Cloudflare Radar | Outage start, end and scale | Minutes to hours | Free (IODA); free API, CC BY-NC (Cloudflare) | Tiered access confuses metrics | Yes |
| NetBlocks | Outage alerts | Minutes | Press alerts | Opaque method | No |
| Companies House / OpenCorporates | That a filing exists | Days | Free (CH); paid API (OC) | Unverified contents before Nov 2025 | Yes (existence only) |
| PACER / CourtListener | Court filings and orders | Same day (PACER) | $0.10/page; RECAP free but partial | Paywall; incompleteness | Partly |
| BLS / official stats | What the agency published | Scheduled | Free API | Political pressure; shutdown gaps | Yes (publication only) |
| Wayback / End of Term | What a page said at time T | Crawl-dependent | Free | Missed content; dynamic pages | Yes |
| SEC EDGAR | Filing content and timestamp | About 1 s after dissemination | Free, no key, 10 req/s | Fake filers | Yes |
| Prediction markets (on-chain) | Someone traded at time T | Real-time | Public chain | Not attribution; market manipulation | Yes |

### Inferences
- Newscash evidence records should carry: `source_tier` (open-recheckable / self-reported / operator-trust), a re-fetch pointer (tile ID, FDSN query, accession number, Wayback URL), and an `availability_risk` flag (state withholding, commercial withdrawal, paywall).
- Verdict expiry should reflect latency patterns. Early verdicts (less than an hour, before seismic review, FIRMS NRT or imagery) should expire quickly. Verdicts awaiting withheld imagery or delayed statistics should be scheduled for re-check.
- The 2025–2026 pattern is that US-government-linked sources (commercial imagery, federal statistics and websites) proved more withdrawable than European open data (Copernicus) or academic infrastructure (IODA). Agents should prefer European and academic open sources as primary pointers where both exist, though this is a judgement, not a measured finding.
- Self-reported broadcasts (ADS-B, AIS, registry filings) should never alone confirm a contested claim. They are best used for refutation through inconsistency, or corroborated with an independent physical sensor (SAR, MLAT, seismic).

### Gaps
- No systematic dataset was found on how often each source class settled or misled news stories. The cases above are illustrative, not representative.
- Whether European data (Copernicus) has ever been restricted over conflict zones: not found. Sentinel data policy is "free to all", but there was no evidence either way on ad hoc restrictions.
- Long-term preservation guarantees: none found for commercial APIs (Cloudflare, Flightradar24) or for OpenSky historical data.
