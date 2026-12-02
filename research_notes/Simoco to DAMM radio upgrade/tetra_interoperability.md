# TETRA interoperability in practice: DAMM TetraFlex alongside another vendor's TETRA network and multi-vendor terminals

Research date: 2 December 2026. Reading notes for the report writer:

- "Cited Findings" are things a source says. Vendor marketing is labelled as a vendor claim.
- "Inferences" include my own practitioner-level reasoning from the standards and the cited material. They are not independently sourced in this session and should be presented as analysis, not fact.
- tcca.info (the primary source for IOP certificates) returned HTTP 404 to every direct fetch in this session, including a direct download attempt. Certificate details below come from search-engine snippets of tcca.info pages and from trade press, not from reading the certificate PDFs. Anything that depends on a certificate's feature table must be checked against the PDF before it goes in a tender or design.
- The Motorola white paper "Interconnecting TETRA systems" is undated in its metadata but is internally dated to about 2009 to 2010 (it refers to an ISI test "in March 2009" and plans for "2010/2012"). It is the most candid source on ISI but it is about 16 years old.

## 1. TCCA IOP certification: what it tests, how to read certificates, what DAMM is certified for, what is commonly not covered

### Takeaway
TCCA IOP certifies one infrastructure release against one terminal release, feature by feature, per TETRA Interoperability Profile (TIP); it is voluntary, manufacturer-funded and a certificate is a snapshot of one software pairing. DAMM TetraFlex has real TCCA certificates with Sepura, Motorola Solutions, Hytera, Piciorgros and (in 2013) Cassidian/Airbus, Funkwerk, Selex and Teltronic terminals, with the latest session found being January 2024 on TetraFlex v8.2, but I could not read the per-feature tables, so which features passed with which terminal is unconfirmed.

### Cited Findings

Process
- The TCCA Technical Forum manages the TETRA IOP process. For each feature a TIP specification is written from the ETSI standards, then an Interoperability Test Plan is produced so that tests are repeatable across sessions. Test sessions run between manufacturers' infrastructure and terminals at a host manufacturer's premises, are witnessed by an independent body, and the body issues the certificates and test reports. Participating manufacturers fund the process. — [Critical Communications Review, June 2025](https://www.criticalcommunicationsreview.com/broadband/news/116288/tcca-appoints-dekra-as-new-tetra-interoperability-certification-partner)
- The independent certification body was DGTCSI-ISCTI (Italian ministry) for more than 20 years. TCCA appointed DEKRA as its replacement, announced June 2025. The article does not give DEKRA's start date. — [Critical Communications Review, June 2025](https://www.criticalcommunicationsreview.com/broadband/news/116288/tcca-appoints-dekra-as-new-tetra-interoperability-certification-partner)
- IOP testing is voluntary; a 2013 TCCA milestone article reported that all 20 TETRA terminal and infrastructure manufacturers at that time took part (older information). — [Critical Communications Review, March 2013](https://criticalcommunicationsreview.com/ccr/news/23874/tcca-marks-tetra-critical-communications-interoperability-milestone)

How to read a certificate (from search summaries of real ISCTI certificates hosted on a Moldovan tender site; I could not open the PDFs themselves)
- A certificate names a specific SwMI and a specific terminal with their software releases. Page 2 lists features grouped by TIP; a main feature can rest on sub-features, each with its own verdict. A feature is "Certified" only if it was successfully tested in the latest session. Certificates distinguish complete testing from spot, regression and witnessed approaches. Features the manufacturer declares unsupported are not tested. The detailed results are in a separate Test Report. — [ISCTI certificate example](https://storage.mtender.gov.md/get/bc16562f-8cdf-46ff-800d-0c6d2099ad55-1543221387943); [ISCTI certificate example](https://storage.mtender.gov.md/get/f2721379-0201-4a81-b50f-d1a402c2d12b-1635230348607)
- TIP areas named in those certificates: Core (TTR001-01: registration, group management, group call, individual call, status messages), Authentication (TTR001-04: SwMI-initiated authentication), Packet Data (TTR001-05: context management), LIP location (TTR001-19), Call Forwarding (TTR001-20). — [ISCTI certificate example](https://storage.mtender.gov.md/get/bc16562f-8cdf-46ff-800d-0c6d2099ad55-1543221387943); [ISCTI certificate example](https://storage.mtender.gov.md/get/65a82824-81da-42e2-a4de-eb0f5e13c834-1635230366154)
- A 2017 to 2018 Krakow session on Motorola Dimetra infrastructure listed call forwarding and callout among the features tested with Airbus, Hytera, Motorola and Sepura terminals. — [Critical Comms (AU), TCCA issues interoperability certificates](https://www.criticalcomms.com.au/content/industry/news/tcca-issues-interoperability-certificates-484311665)
- A 2009 presentation counts DMO terminal, DMO gateway and DMO repeater certificates as separate categories from TMO certificates (older information). — [2009 TETRA presentation (Dowling), SlideShare](https://fr.slideshare.net/deepakecrbs/india2009-dowling)

DAMM certificates that exist (TCCA page titles and snippets only)
- Test Session #195, DAMM Cellular Systems, Sønderborg, January 2024, TMO multi-vendor session on "TETRAFLEX v8.2 Infrastructure". Certificates exist for Hytera PT890Ex and Sepura SC21. — [TCCA session 195 page](https://tcca.info/interoperability/195-damm-tmo-multi-test-session-january-2024/); [Hytera PT890Ex certificate](https://tcca.info/documents/195_Certificate_IDam_Tetraflex_THyt_PT890Ex_v1.pdf/); [Sepura SC21 certificate](https://tcca.info/documents/195_Certificate_IDam_Tetraflex_TSep_SC21_v1.pdf/)
- Trade press confirms the January 2024 DAMM session covered TMO testing of radios from Sepura, Motorola Solutions and Hytera, supervised by DGTCSI-ISCTI. Specific Motorola models and the features tested are not stated. — [MCXtend, April 2024](https://www.mcxtend.com/news/New-TETRA-Interoperability-Test-Results-Released)
- The search summary of the Hytera PT890Ex certificate says each feature is shown as "Certified", "Not Supported" or a partial pass count, and that "individual and group addressed" items are marked not supported on that certificate. This is a snippet reading; which TIP that line belongs to is unknown. — [Hytera PT890Ex certificate](https://tcca.info/documents/195_Certificate_IDam_Tetraflex_THyt_PT890Ex_v1.pdf/)
- May 2019 session at Sønderborg: certificate for TetraFlex SwMI with Sepura STP9000. — [TCCA certificate, session 174](https://tcca.info/documents/174_0519_Certificate_IDam_Tetraflex_TSep_STP9000_v1.pdf/); [TCCA session 174 page](https://tcca.info/interoperability/100082141-2/)
- November 2019: DAMM TMO single-vendor session (#179); terminal vendor not visible in the snippet. — [TCCA session 179 page](https://tcca.info/interoperability/179-damm-tmo-single-session-november-2019/)
- A DAMM and Motorola Solutions TMO single test session exists (search summary dates it to 2016). — [TCCA page](https://tcca.info/interoperability/damm-motorola-solutions-tmo-single-test-session/)
- 2013 DAMM TetraFlex TMO multi test session; search summary lists Cassidian (now Airbus), Funkwerk, Hytera, Selex, Sepura and Teltronic terminals. — [TCCA page](https://tcca.info/interoperability/damm-tetraflex-tmo-multi-test-session-2013/)
- 2012: DAMM and Piciorgros (Funk-Electronic Piciorgros, TETRA data modems) TMO single test session, Sønderborg, June 2012. — [TCCA page](https://tcca.info/interoperability/damm-piciorgros-tmo-single-test-session-2012/); [TCCA certificate](https://tcca.info/documents/certificates_v1_tetraflexdami_tmo-100_pict_0612.pdf/)
- DAMM's own 2013 statement: it had finished IOP testing "with all major terminal providers" following the TCCA process, about 200 single tests per radio (vendor claim, older). — [Critical Communications Review, May 2013](https://www.criticalcommunicationsreview.com/ccr/news/24682/damm-finalizes-iop-test-with-all-major-terminal-providers)
- DAMM brochure claim: TetraFlex is built for full interoperability with all TETRA terminals (vendor claim, not a test result). — [DAMM system brochure on Issuu](https://issuu.com/vhfgroup/docs/damm_system_bro_eng)

What sits outside or at the edge of IOP
- Terminal manufacturers have to build the superset of every infrastructure's functions to be interoperable everywhere; two infrastructures that both pass IOP still differ in implementation (the paper's examples: single-slot packet data, scanning and MS-ISDN dialling on one; multi-slot packet data and GCK air interface encryption on the other). (About 2009.) — [Motorola white paper, Interconnecting TETRA systems](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- Emergency alarm is implemented differently between vendors: group-addressed on one network, individually addressed on another, needing an inter-working function to translate. (About 2009.) — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- End-to-end encryption is standardised only as a framework by TCCA SFPG and "much liberty is left to the TETRA vendors on how to implement E2EE" (Airbus's wording, via search summary). — [Airbus TETRA infrastructure page](https://criticalcommunications.airbus.com/en/tetra/infrastructure)

### Inferences
- A certificate is evidence for one infrastructure release and one terminal firmware. The mine's actual pairing (its TetraFlex release against the firmware in its existing radios) will almost certainly differ from the certified pairing. Treat certificates as a shortlist filter and run a site acceptance test of the mine's own feature list against the radios it actually owns.
- For any terminal model the mine already has on the surface network, ask DAMM for the specific TCCA certificate and test report for that model. From what I could see, Sepura (SC21, STP9000), Hytera (PT890Ex) and Motorola (models unknown) are covered by sessions; Airbus terminals were last seen in a DAMM session in 2013.
- The PT890Ex is an intrinsically safe portable, which matters for underground coal; its DAMM certificate is the one most worth reading in full.
- Areas that are typically vendor-specific even where a TIP exists, and should be tested rather than assumed (practitioner knowledge, not sourced in this session): DGNA behaviour and limits, OTAR of SCK/GCK, terminal programming tools and codeplugs (always proprietary per terminal vendor), supplementary services beyond late entry and priority, callout, status value meanings, WAP/packet data performance, remote stun/kill behaviour, and anything using a terminal vendor's proprietary location or telemetry format rather than LIP.
- The folder name for this project is "Simoco to DAMM". If the existing surface system is a Simoco system it may be DMR (Simoco Xd) or analogue rather than TETRA. In that case nothing in the TETRA-to-TETRA air interface or ISI material applies, and the interop route is a gateway (DAMM Group Bridge supports analogue donor radios, see section 2). DAMM's BS422 base station also carries DMR Tier III: the DMR Association lists 2022 IOP certificates for "DAMM Tetraflex BS422" with Aselsan and Tait terminals. — [DMR Association certificate list](https://dmrassociation.org/iop-certificates-and-test-results.html). The report writer should confirm the surface technology before leaning on this file.

### Gaps
- I could not open any DAMM certificate PDF, so I cannot state which TIPs (authentication, air interface encryption class 2/3, DGNA, packet data, LIP, callout, emergency call, pre-emption) are certified on TetraFlex with any terminal. I am not asserting any of them.
- No confirmation of a DAMM IOP session after January 2024, or of any DAMM certificate with current Airbus (TH1n, TH9 successors) or Teltronic terminals after 2013.
- No source found listing the complete current TIP catalogue with numbers; only the five TIPs above were confirmed.
- No evidence found of DAMM certificates for DMO gateway or DMO repeater (those are terminal-side features in any case).

## 2. TETRA ISI: state of the standard and deployments, DAMM's position, realistic alternatives

### Takeaway
ISI is a real ETSI standard with a handful of national cross-border deployments, but it delivers a limited "break-connect" subset of services, was built for nationwide public safety networks, and is by Motorola's own account too heavy for small systems. I found no evidence DAMM has a certified standard ISI; DAMM instead sells terminal-modem-based bridges (Group Bridge, Enhanced Bridge, Network Bridge), which are the practical route for a mine.

### Cited Findings

Standard
- ISI is defined in ETSI EN 300 392-3 (multiple sub-parts; sub-part 9 is the transport-independent general design) with later TS 100 392-3-x parts. — [ETSI EN 300 392-3-9](https://www.etsi.org/deliver/etsi_en\300300_300399\3003920309\01.02.01_60\en_3003920309v010201p.pdf); [ETSI TS 100 392-3-10](https://www.etsi.org/deliver/etsi_ts\100300_100399\1003920310\01.01.01_60\ts_1003920310v010101p.pdf)
- A 2018 revision added IP transport for ISI; before that a dedicated E1 link was needed. — [Critical Comms (AU), TETRA interconnections boosted by IP-based capability](https://www.criticalcomms.com.au/content/industry/article/tetra-interconnections-boosted-by-ip-based-capability-1036762032); [Critical Communications Review, July 2018](https://www.criticalcommunicationsreview.com/video/news/97033/new-ip-based-capability-accelerates-tetra-networks-interconnection)
- Classic ISI runs on E1 circuits carrying QSIG and ROSE, point to point between networks, carrying mobility, security, call control, short data, telephony and supplementary services. CAPEX and OPEX are "significant" and "only practical for large nationwide networks". (About 2009.) — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)

ISI IOP phases (from the TETRA Association "ISI Adoption" paper, April 2008, as summarised by Motorola)
- Phases 1 and 2: authentication, individual call (four migration scenarios), group call (in and out of the group's home SwMI), telephone call, status, SDS.
- Phase 3: mobility management (migration authorised by home SwMI through pre-provisioning in the foreign SwMI; group access management), air interface encryption with DCK, emergency call, end-to-end encryption, supplementary services (calling line ID, talking party ID, pre-emptive priority call, late entry, air-ground-air).
- Phase 4: enable/disable, individual DGNA, call barring, OTAR of GCK and SCK, packet data.
- At the time of the paper, phases 3 and 4 were incomplete in ETSI and some elements were not agreed. — [Motorola white paper, Appendix 1 and 2](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)

What ISI does and does not give
- ISI gives a migrated terminal "a subset of basic services"; handover between networks is "break-connect", not seamless. A terminal clings to its home network until the signal is unusable, then scans for other networks, which takes "a few seconds to half a minute or more", before migrating. — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- "The cryptographic systems that protect each network either side of the ISI are completely independent, even if those networks are supplied by the same manufacturer." — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- Motorola's stated disadvantages of building one operational network out of different vendors' systems joined by ISI: severely limited functionality for all users, more dropped calls, higher audio delay and longer call set-up, disjointed security management only as strong as the weakest implementation, no common network management, higher total cost of ownership. Note Motorola has a commercial interest in single-vendor networks. — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- "ISI might be too heavy an interface to enable smaller systems to be interconnected"; smaller suppliers have preferred alternative, bespoke IP-based solutions offering a subset of ISI services. — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)

Certification and deployments
- First multi-vendor ISI IOP certificate: Motorola Dimetra IP 6.1 with EADS (now Airbus) TETRA System Rel 5.5, March 2009, covering individual call and short data only, no group call; described as a technical milestone, not operational readiness. — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- TCCA's ISI Working Group wrote ISI TIPs as the basis for testing; the profiles are in the members' area. The EU ISITEP project (ended mid-2010s) reported ISI "not yet fully available at industrial level among multivendor network infrastructures". — [CORDIS, ISITEP final report summary](https://cordis.europa.eu/project/id/312484/reporting)
- Operational ISI: Norway's Nødnett (Motorola) and Sweden's Rakel (Airbus) were linked in 2016/2017; Finland's Virve and Nødnett in 2018. — [Motorola newsroom, February 2017](https://newsroom.motorolasolutions.com/news/nordic-countries-expand-cross-border-tetra-communication.htm); [Critical Communications Today, Northern powerhouse](https://www.criticalcomms.com/content/features/northern-powerhouse)
- Even on the Nordic ISI, a terminal must have cross-border provisioning ordered from the national operator before it works on the neighbouring network. — [DSB Finland-Norway guidelines](https://dsb.no/siteassets/nodnett/brukerveiledninger/guidelines-fino-eng-1.pdf)

Alternatives to ISI (Motorola's taxonomy, about 2009, still the clearest framing)
- Analogue patching between networks: 4-wire audio between consoles of each network. Group audio only, no TETRA identities passed. Minimal cost. The 2003 to 2005 Three-Country Pilot used this plus aligned fleet maps and pre-provisioned radios, and did not support emergency call, encryption, individual call, status or SDS between systems.
- Digital interfacing between networks: manufacturer-specific digital interfaces (console or gateway APIs) or "a fixed mobile connection from one network operating within coverage of another network". Avoids double vocoding, can carry E2EE audio untouched, but only the lowest common denominator of functions is available between vendors.
- Multiple MNI in terminals: user manually selects another pre-provisioned network. ISSIs must be coordinated between the networks and, if security is used, the authentication session keys (KS, KS') must be coordinated between them.
- Air Interface Migration (AIM): terminal automatically selects another network from a pre-provisioned list when home coverage is lost. Same ISSI and key coordination burden unless full ISI ITSI migration and authentication over ISI are deployed. Calls back to home users still need an inter-system connection (patch, digital interface or ISI).
— [Motorola white paper, section 6](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)

DAMM's interconnection products (all vendor claims; no independent verification found)
- TetraFlex Group Bridge: Windows application attached to a TetraFlex node over IP; uses a standard TETRA mobile radio as a donor into the other TETRA network, or an analogue mobile radio into an analogue network. Carries group calls and SDS between independent networks. One Group Bridge supports up to 32 bridges; a group can span up to four networks in any TETRA/analogue mix; a node supports up to 200 Group Bridge applications. Encryption and emergency handling are not described. — [Mining Technology product page](https://www.mining-technology.com/products/tetraflex-group-bridge/)
- TetraFlex Enhanced Bridge: adds individual calls and terminal migration. "Each group uses one radio modem." When a foreign terminal migrates into or powers on in the DAMM network, the bridge has a TETRA modem register in the foreign network as a "virtual subscriber" using that terminal's ISSI; modems are assigned from a table by priority and availability and released when the terminal goes home or powers off. DAMM says it "can be used as an Inter-System Interface (ISI)" and does not depend on the feature set or software version of the existing system. — [Critical Communications Review, TetraFlex Enhanced Bridge](https://www.criticalcommunicationsreview.com/lte/company/solution/100595/tetraflex-enhanced-bridge)
- TetraFlex Network Bridge (launched October 2020): positioned for extending an existing TETRA network from another supplier with a DAMM expansion. Claims group calls and SDS, individual calls and SDS, and "free roaming between the networks" so that it "feels like one network", with terminal users keeping home-network features. No technical method, limits, encryption behaviour or supported vendors are published. — [Critical Communications Review, October 2020](https://www.criticalcommunicationsreview.com/tetra/news/103810/damm-introduces-network-bridging-application); [Critical Comms (AU) product listing](https://www.criticalcomms.com.au/content/radio-systems/product/damm-tetraflex-network-bridge-749359645)

### Inferences
- DAMM's "can be used as an ISI" is a functional comparison, not a claim of ETSI ISI compliance. The described mechanism is donor modems on the other network's air interface. I found no TCCA ISI certificate involving DAMM and no DAMM statement of ETSI EN 300 392-3 support. The report should say DAMM offers an ISI substitute, not ISI.
- Consequences of a modem-based bridge that follow from the mechanism (analysis, not vendor-stated):
  - Capacity is bounded by modem count: one modem per bridged talkgroup, plus one modem per concurrently migrated terminal needing individual reachability. A mine with, say, 20 shared talkgroups needs about 20 donor radios plus spares, with antenna combining and surface-network coverage at the bridge site.
  - Each bridged call consumes a traffic channel on the surface site serving the donor radios, and all bridged groups load that one site.
  - Audio is likely decoded and re-encoded unless the bridge passes ACELP frames through the modem's PEI in TETRA-encoded form; DAMM does not say. Call set-up is two set-ups in series, so expect added delay and occasional clipped first syllables.
  - The donor radio is a normal subscriber on the surface network: the surface operator must provision its ISSI, group attachments and authentication key. Air interface encryption terminates at the donor radio and restarts in the DAMM network; E2EE would pass only if the bridge is transparent to the payload.
  - Talking party identity across the bridge is not guaranteed: the surface network sees the donor radio's ISSI as the talker unless the bridge relays identity in some other way. Emergency call and pre-emptive priority across the bridge are not described by DAMM and must be tested.
  - The bridge PC and donor radios are a single point of failure between surface and underground unless duplicated.
- Dispatcher-level patching (a console that is connected to both networks and patches groups) is the other common practical route. It needs a console product with interfaces to both vendors' APIs, or two consoles joined by 4-wire audio. Third-party interoperability gateways and SIP/RoIP gateways do the same job at audio level with loss of identity and data. None of these were researched to a product level in this session.
- If the surface network is Motorola Dimetra or Airbus, a true ISI link to DAMM is not a realistic option on the evidence found: only the large public-safety vendors have certified ISI, and DAMM has not.

### Gaps
- Current (2024 to 2026) list of vendors with TCCA ISI certificates, and which features (group call, phase 3 items) are certified: not found. Motorola and Airbus are the only vendors I can confirm have ISI in operation (Nordic links). Whether Hytera, Sepura/Teltronic or Rohill have certified ISI is unknown.
- No lessons-learned report on real ISI operation was found.
- No published technical description, limits or field reference for DAMM Network Bridge. Which surface vendors it has been deployed against is unknown. This is the single most important item to get from DAMM in writing, with a reference site.
- Whether DAMM bridges preserve talking party ID, emergency status, priority and E2EE across the bridge: not stated anywhere I could find.
- SIP trunking between SwMIs: TetraFlex has a voice gateway product in DAMM's range, but I did not find a source on using SIP as an inter-TETRA trunk, so I make no claim.

## 3. Extending the existing vendor underground versus a separate DAMM network; terminal migration between two networks

### Takeaway
A single-vendor extension gives full feature parity, one subscriber database and one key set; two networks from two vendors always means a subset of services between them and a visible break when a radio moves from one to the other. If two networks are chosen, the workable patterns are (a) radios provisioned on both networks with manual or automatic network selection plus a bridge for cross-network calls, or (b) DAMM's Network Bridge if its "free roaming" claim survives testing.

### Cited Findings
- Networks joined by ISI (or anything short of it) remain independent networks; the terminal sees a different Mobile Network Identity from each and treats one as home. — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- Moving between networks is slow compared with cell reselection inside one network: the terminal holds its home network until unusable, then scans, "a few seconds to half a minute or more". Inside a home network handover is "near-seamless". — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- "Unless manufacturers' implementations are completely identical ... a migrated terminal will only have access to a subset of basic services." Interconnecting small systems gives acceptable service only if they have exactly the same functionality and performance, which "can only be guaranteed if the infrastructure is sourced from the same manufacturer to the same specification". (Motorola has a commercial interest in this conclusion.) — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- Multi-network terminals: with multiple MNI or AIM the ISSI must be coordinated and consistent between the two networks, and if authentication is used the keys must be "closely and continuously coordinated" between them. — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- DAMM's Network Bridge is sold for exactly the "extend another supplier's network" case and claims users keep home-network features (vendor claim). — [Critical Communications Review, October 2020](https://www.criticalcommunicationsreview.com/tetra/news/103810/damm-introduces-network-bridging-application)
- DAMM lists connecting remote systems and "extending the main network with indoor coverage" as Group Bridge uses (vendor claim). — [Mining Technology product page](https://www.mining-technology.com/products/tetraflex-group-bridge/)

### Inferences
- The clean technical alternative to two networks is a third pattern not covered by any source above: make the new DAMM system the single network for both surface and underground and migrate surface users onto it over time, using the bridge only during the transition. DAMM markets Group Bridge for "soft migration" (cited above for analogue to TETRA). This removes the permanent seam at the portal.
- The portal is the worst place for a network boundary. Vehicles and people cross it constantly, a migrating radio is unreachable for seconds to tens of seconds, and calls in progress drop. If two networks are kept, design overlapping coverage at the portal and a clear rule for which network the radio prefers, and test what happens to a radio that is in a call or in emergency while crossing.
- Provisioning implications of two networks (practitioner analysis):
  - Each network broadcasts its own MCC/MNC. Private networks often use arbitrary or default MNCs; check the two systems do not share the same MCC/MNC by accident, because a terminal cannot tell them apart and will try to register on the wrong one with the wrong key.
  - Every radio that must work on both needs a subscriber record on both SwMIs, the same ISSI on both (simplest), group memberships on both, and, if authentication is on, its key K loaded into both authentication centres. K is normally delivered by the terminal vendor to the operator in an encrypted file tied to the network's key-loading tools; getting the same K into a second vendor's SwMI is a process question to settle with both vendors early.
  - Whether a given terminal model supports more than one network profile, and whether it switches automatically or by menu, is terminal-vendor-specific. Automatic is essential for underground workers.
- Decision factors for single network versus two: spectrum (one set of channels and a common frequency plan versus two), feature parity, dispatcher view (one console sees all users versus bridge-limited view), emergency handling across the seam, redundancy (an underground network that survives loss of the surface core can be an advantage of a separate system, but a DAMM node can also be designed to stand alone inside one DAMM network), cost of donor radios and bridge, and who supports the interface when it fails (two vendors and an integrator).

### Gaps
- No independent case study found of a mine or industrial site running DAMM underground bridged to another vendor's TETRA on the surface.
- No source confirming which terminal models support multiple network profiles with automatic selection, or their switching time.
- How DAMM Network Bridge achieves "free roaming" without the terminal holding a second network profile is not explained anywhere; it may still need dual provisioning.

## 4. Security interoperability: authentication, air interface encryption, TEA algorithms, key management, E2EE, export control

### Takeaway
Each SwMI is its own cryptographic island: authentication keys and air interface keys are per network, and nothing short of ISI with authentication transfers them, so two vendors' networks means two key sets or no air interface security on one of them. TEA1 should be treated as cleartext since 2023; the TEA Set B algorithms (TEA5 to 7) are published, but I found no confirmed product availability, and the Australian export/licensing position for a commercial mine was not established.

### Cited Findings

Standards
- TETRA security (EN 300 392-7) defines security classes and OTAR functions for SCK and GCK. — [ETSI EN 300 392-7](https://www.etsi.org/deliver/etsi_en\300300_300399\30039207\02.01.01_60\en_30039207v020101p.pdf)
- Original algorithm set: TAA1 for authentication and key distribution, TEA1 to TEA4 for air interface encryption. — [Forescout](https://www.forescout.com/blog/new-tetraburst-vulnerabilities-how-to-mitigate-risk)
- ETSI introduced Set B (TEA5, TEA6, TEA7) in October 2022 and made the algorithms public in 2024. Specifications: TS 104 053-1 (Set A, published July 2024) and TS 104 053-2 (Set B, V1.1.1 July 2024, V1.2.1 February 2025). Management rules for TEA5 and TEA6 are TS 101 053-5 and -6. — [ETSI TS 104 053-2 V1.2.1](https://www.etsi.org/deliver/etsi_ts/104000_104099/10405302/01.02.01_60/ts_10405302v010201p.pdf); [IACR ePrint 2024/2045](https://eprint.iacr.org/2024/2045.pdf); [Critical Comms (AU), five TETRA vulnerabilities](https://www.criticalcomms.com.au/content/radio-systems/article/five-tetra-vulnerabilities-found-as-full-findings-released-62224479)
- ETSI TR 104 291 covers additional security measures including new authentication and air interface encryption algorithms. — [ETSI TR 104 291](https://www.etsi.org/deliver/etsi_tr/104200_104299/104291/01.01.01_60/tr_104291v010101p.pdf)

Who may use which algorithm
- TEA1 was intended for commercial use and restricted export; TEA2 for European public safety; TEA3 for public safety in countries the EU considers friendly; TEA4 is another commercial algorithm that is "hardly used". — [Hackaday, July 2023](https://hackaday.com/2023/07/27/did-tetra-have-a-backdoor-hidden-in-encrypted-police-and-military-radios); [Critical Comms (AU)](https://www.criticalcomms.com.au/content/radio-systems/article/five-tetra-vulnerabilities-found-as-full-findings-released-62224479)
- Forescout states TEA1 "is the only algorithm which can legally be used by operators of non-emergency service networks"; unless an operator uses the national emergency network it must use TEA1 or cleartext. This is a security vendor's generalisation, not a legal source, and not specific to Australia. — [Forescout](https://www.forescout.com/blog/new-tetraburst-vulnerabilities-how-to-mitigate-risk)
- ETSI says its security standards are "designed for and subject to export control regulations which determine the strength of the encryption". — [The Register, July 2023](https://www.theregister.com/2023/07/24/tetra_radio_security_flaws/)

TETRA:BURST (Midnight Blue, disclosed July 2023)
- CVE-2022-24402: TEA1 key reduced from 80 bits to a size brute-forceable in minutes on consumer hardware (32 bits effective). Cannot be fixed by firmware because it is in the algorithm. Passive attack.
- CVE-2022-24401: keystream depends on publicly broadcast network time, enabling decryption-oracle attacks (all TEAs, active attack, critical).
- CVE-2022-24404: no cryptographic integrity on air interface traffic (malleability).
- CVE-2022-24403: weak identity obfuscation allows tracking.
- CVE-2022-24400: authentication flaw lets an attacker set DCK to 0 (low).
- Mitigations: firmware updates for 24401/24404/24400, E2EE or VPN/TLS over the data bearer, treat TEA1 as cleartext-equivalent, migrate to TAA2/Set B long term.
- For industrial users, TEA1 decryption plus injection allows manipulation of SCADA traffic carried over TETRA. — [Forescout](https://www.forescout.com/blog/new-tetraburst-vulnerabilities-how-to-mitigate-risk); [The Register](https://www.theregister.com/2023/07/24/tetra_radio_security_flaws/)
- ETSI's position: weaknesses acknowledged in TEA1; none found in TEA2 and TEA3. — [Critical Comms (AU)](https://www.criticalcomms.com.au/content/radio-systems/article/five-tetra-vulnerabilities-found-as-full-findings-released-62224479)

2TETRA:2BURST (Midnight Blue, Black Hat USA, August 2025)
- CVE-2025-52941: E2EE algorithm ID 135 is an intentionally weakened AES-128 with 56 bits effective strength.
- CVE-2025-52943: in networks that support more than one air interface algorithm, the easily recovered TEA1 key can be used to decrypt traffic protected by the stronger algorithm.
- The E2EE findings specifically concern the Sepura Embedded E2EE solution; other E2EE implementations may be affected similarly. — [iTnews, August 2025](https://www.itnews.com.au/news/researchers-poke-further-holes-in-tetra-encrypted-wireless-comms-619502); [SecurityWeek](https://www.securityweek.com/tetra-radio-standard-vulnerabilities-can-expose-military-comms-industrial-systems/)

Across two networks
- Cryptographic systems on each side of an inter-system link are completely independent, even with the same manufacturer; there were "still no agreed solutions" for security across ISI at the time (about 2009). — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- In the ISI phasing, authentication is in phase 1 and 2, DCK air interface encryption and E2EE in phase 3, OTAR of GCK/SCK in phase 4. — [Motorola white paper, Appendix 1](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- National E2EE solutions are "completely incompatible" between different user communities. — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- E2EE is standardised by TCCA SFPG as a framework with much left to vendors. — [Airbus TETRA infrastructure page](https://criticalcommunications.airbus.com/en/tetra/infrastructure)

### Inferences
- Background on the key hierarchy, from the standard (EN 300 392-7), for the report writer: K is the per-terminal authentication key held in the terminal and the network's authentication centre. Class 1 is no encryption; class 2 uses a static cipher key (SCK) shared by all terminals; class 3 uses a derived cipher key (DCK) per terminal from authentication, with a common cipher key (CCK) for downlink group traffic and optional group cipher keys (GCK). OTAR distributes SCK/CCK/GCK over the air. I am stating this from knowledge of the standard, not from a page read in this session.
- For two networks with shared radios:
  - Class 3 on both requires each radio's K in both authentication centres. A terminal has one K per network profile at best; whether it can hold a different K per network depends on the terminal.
  - Class 2 requires the SCK set loaded in the radios and both SwMIs; if both networks use the same TEA and the same SCK this is workable but ties both networks' security together.
  - The TEA variant is fixed in terminal hardware/firmware at order time. Every radio must have the algorithm that both networks use. A TEA1 fleet on the surface forces TEA1 (or clear) underground for those radios. Do not mix TEA1 with a stronger algorithm on a network carrying the same traffic, given CVE-2025-52943.
  - Via a donor-radio bridge, air interface encryption simply terminates at the donor radio on the surface side and is re-applied on the DAMM side; no key sharing between SwMIs is needed. This is a practical advantage of the bridge approach.
  - OTAR implementations are a known area of vendor variation; do not plan on one network's key management facility rekeying radios for the other.
- For a mine, the realistic threat from weak air interface encryption is to telemetry and control data over SDS/packet data (CVE-2022-24402 plus injection), more than voice privacy. Application-layer protection (VPN/TLS, authenticated SCADA protocols) is the mitigation that does not depend on either vendor.
- Export control: TEA choice is normally settled by the supplier's export licence from the country of manufacture (Denmark/EU for DAMM) and the algorithm's management rules, not by the buyer. A commercial Australian mine should expect to be offered TEA1 by default and should ask DAMM and the terminal vendor directly whether TEA3, or a Set B algorithm, can be licensed for it.

### Gaps
- Which TEA algorithms and security classes TetraFlex supports, and whether DAMM offers TEA5/6/7 or TAA2: no source found. Not asserted.
- Which terminals ship with Set B algorithms as of 2026 and any migration timeline: not found.
- Intended user group for each of TEA5, TEA6, TEA7 (which one replaces TEA1 for commercial users): not confirmed from the management-rule documents in this session.
- Australian position (Defence Export Controls / DSGL treatment of TETRA encryption on import and re-export, any ACMA condition, whether Australian commercial users can obtain TEA3): no source found. The Forescout "TEA1 only" statement should not be presented as Australian law.
- Vendor patch status for CVE-2022-24401/24404/24400 on DAMM infrastructure and on specific terminals: not found.

## 5. DMO, DMO gateway and DMO repeater interoperability; underground fallback

### Takeaway
DMO features are terminal-side and are certified between terminal vendors under separate TCCA DMO certificate categories; I found very little current, citable material on cross-vendor DMO gateway/repeater behaviour, so this must be tested with the mine's own radio models.

### Cited Findings
- DMO is part of the ETSI TETRA standard alongside the air interface, ISI and PEI. — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- TCCA IOP has separate certificate categories for DMO terminals, DMO gateways and DMO repeaters (2009 counts, older information). — [2009 TETRA presentation (Dowling), SlideShare](https://fr.slideshare.net/deepakecrbs/india2009-dowling)
- Mobile radios can act as a DMO gateway to the trunked network; Motorola states this for its MTM5400 and MTM5500. — [Motorola MTM5000 series page](https://www.motorolasolutions.com/en_xu/products/tetra/terminals/mtm5000.html)
- The January 2024 DAMM session and the certificates found are TMO (trunked mode) only. — [MCXtend, April 2024](https://www.mcxtend.com/news/New-TETRA-Interoperability-Test-Results-Released)

### Inferences
- DMO does not involve the infrastructure, so DAMM versus another SwMI is irrelevant to DMO terminal-to-terminal operation. What matters is the mix of terminal vendors and that all radios share DMO frequencies, DMO talkgroup GSSIs, the DMO MNI setting and, if used, DMO SCKs.
- A DMO gateway is a mobile radio registered on a TMO network, so it has to be provisioned on whichever network it faces (DAMM underground, or the surface network) and works with that network like any other terminal. Gateway-to-terminal behaviour across vendors (gateway presence signalling, priority/pre-emption through the gateway, emergency through the gateway) is the area to test.
- Underground fallback use: DMO talk-around when a section loses coverage or the leaky feeder/base station fails; a vehicle-mounted gateway or repeater to extend coverage at a working face. Limits to plan for: one call at a time per DMO channel, gateway mode gives one talkgroup back to the network, individual calls and data are restricted, and repeaters add a second frequency or timeslot arrangement depending on type. These are general properties of TETRA DMO from the standard, not sourced in this session.
- Intrinsically safe requirements may rule out many gateway/repeater-capable mobiles in underground coal; check which IS-certified units support repeater or gateway mode.

### Gaps
- No current TCCA DMO TIP list or DMO certificates between specific vendors were retrieved.
- No source found on cross-vendor DMO repeater (type 1A/1B) compatibility or on DMO use in underground mines.
- Whether DAMM offers any infrastructure-side support specific to DMO gateways (for example gateway presence handling) is unknown.

## 6. Fleet map and numbering: GSSI/ISSI alignment, talkgroup mapping, emergency, priority, late entry, scanning

### Takeaway
Any non-ISI interconnection relies on manually aligned fleet maps and pre-provisioned radios, exactly as the Three-Country Pilot did; emergency call and priority are the features most likely to behave differently on either side of the seam.

### Cited Findings
- The Three-Country Pilot "interim ISI" consisted of: alignment of fleet maps between the systems, pre-provisioning of the radios that would migrate, pre-provisioning of network services for those radios, and analogue audio patching of group calls. It did not support emergency call, encryption, individual call, status or SDS between systems. — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- With multiple MNI or AIM, the migrating terminal's ISSI has to be coordinated and consistent between home and foreign networks. Full ITSI migration over ISI is what removes that need. — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- Emergency alarm addressing differs between vendors (group-based versus individual-based) and needs an inter-working function between them. — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- In the ISI phasing, emergency call, pre-emptive priority, late entry and talking party ID are phase 3 items and individual DGNA is phase 4, meaning they were the later and harder features even with full ISI. — [Motorola white paper, Appendix 1](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- Vendors differ on scanning support (given as an example of a feature one network has and another lacks). — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- DAMM Group Bridge maps groups one bridge per group, up to 32 bridges per application, and DAMM Enhanced Bridge uses "one radio modem per group". — [Mining Technology product page](https://www.mining-technology.com/products/tetraflex-group-bridge/); [Critical Communications Review](https://www.criticalcommunicationsreview.com/lte/company/solution/100595/tetraflex-enhanced-bridge)

### Inferences
- Recommended alignment for two networks sharing radios (analysis):
  - One ISSI per radio, identical on both networks; reserve non-overlapping ISSI ranges for donor radios, dispatchers, gateways and data modems.
  - Shared talkgroups use the same GSSI on both networks so one radio codeplug folder works either side; network-specific groups use distinct ranges. A bridge then maps like to like.
  - Decide which groups are bridged permanently (emergency, mine control, all-call) versus on demand, because each permanent bridge costs a donor radio and a surface channel during calls.
  - Emergency: define one behaviour (emergency group call to a fixed emergency group is the simplest to make consistent across vendors and bridges), confirm the emergency priority flag survives the bridge, confirm the dispatcher on each side sees who raised it. If identity is lost across the bridge, the control room must be on the same network as the caller or have a console on both.
  - Priority and pre-emption levels are numbered per network and are not carried through a donor radio; the donor radio's own priority on the surface network is what counts. Give donor radios for the emergency group the highest priority.
  - Late entry works inside each network independently; across a bridge the bridge radio is already in the call, so late entry on the far side behaves normally once the bridged call exists.
  - Scanning and priority-scan behaviour are terminal features configured in each vendor's programming tool; with mixed terminal brands expect different user behaviour even on one network.
  - DGNA from the surface network's dispatcher will not reach into the DAMM network and vice versa.
- All of the above disappears with a single network, which is the main operational argument for either extending the surface vendor underground or replacing the surface network with DAMM.

### Gaps
- No source found describing how DAMM's bridges handle emergency calls, priority or talking party identity.
- No public guidance found on Australian private-network MCC/MNC or ISSI allocation practice.

## 7. Data: SDS, status, packet data, LIP location, application APIs

### Takeaway
SDS, status, packet data context management and LIP location are standardised on the air interface and have TIPs; everything on the network side (dispatcher APIs, application gateways, location servers, telemetry integration) is proprietary per infrastructure vendor, so applications written for the surface network will not connect to TetraFlex without rework.

### Cited Findings
- Status messages are part of the Core TIP (TTR001-01); Packet Data (TTR001-05, context management) and LIP location (TTR001-19) have their own TIPs. — [ISCTI certificate example](https://storage.mtender.gov.md/get/bc16562f-8cdf-46ff-800d-0c6d2099ad55-1543221387943); [ISCTI certificate example](https://storage.mtender.gov.md/get/65a82824-81da-42e2-a4de-eb0f5e13c834-1635230366154)
- Status and SDS are ISI phase 1 and 2 features; packet data is phase 4 (the last). — [Motorola white paper, Appendix 1](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- Packet data implementations differ between infrastructures (single-slot versus multi-slot given as an example). — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- Subsystems inside the infrastructure such as consoles and base stations were deliberately not standardised in TETRA; inter-network digital interfaces are "manufacturer specific" (console gateways, proprietary APIs). — [Motorola white paper](https://www.motorolasolutions.com/content/dam/msi/docs/business/_documents/white_paper/_static_files/interconnecting_tetra_systems.pdf)
- DAMM Group Bridge carries SDS (group) between networks; Enhanced/Network Bridge adds individual SDS (vendor claims). No mention of status, packet data or location across the bridge. — [Mining Technology product page](https://www.mining-technology.com/products/tetraflex-group-bridge/); [Critical Communications Review, October 2020](https://www.criticalcommunicationsreview.com/tetra/news/103810/damm-introduces-network-bridging-application)
- DAMM has certified with Piciorgros, a TETRA data-modem maker used for telemetry (2012, older). — [TCCA page](https://tcca.info/interoperability/damm-piciorgros-tmo-single-test-session-2012/)
- The Hytera PT890Ex certificate on TetraFlex v8.2 shows some "individual and group addressed" items as not supported (snippet only; could relate to SDS or another TIP). — [TCCA certificate](https://tcca.info/documents/195_Certificate_IDam_Tetraflex_THyt_PT890Ex_v1.pdf/)
- Data carried over TETRA with TEA1 can be decrypted and injected; protect SCADA with end-to-end or point-to-point encryption above TETRA. — [Forescout](https://www.forescout.com/blog/new-tetraburst-vulnerabilities-how-to-mitigate-risk)

### Inferences
- Standard and portable across vendors: SDS types 1 to 4 and SDS-TL on the air interface, status values as numbers, LIP as the location message format, the PEI (AT command) interface on terminals for attached data devices, packet data as an IP bearer.
- Not standard: the meaning assigned to each status number (a fleet-map decision that must be aligned by hand), SDS delivery reports and store-and-forward behaviour, where LIP reports are sent and how the location server exposes them, how underground location (beacons, last-known-cell) is represented since LIP assumes GNSS, the application/dispatcher API of each SwMI, voice recording interfaces, and network management.
- Practical effect for the mine: a dispatch console, tracking system, telemetry head-end or voice recorder integrated with the surface SwMI's API will see only surface users. To see underground users it needs either an integration to DAMM's TetraFlex API as well, or a multi-vendor dispatch product, or all location/SDS must be forwarded through the bridge (which DAMM documents only for SDS).
- Packet data sessions will not survive a move between the two networks; the radio gets a new context and probably a new IP address on the other network. Telemetry devices should be fixed to one network.

### Gaps
- No documentation found in this session on the DAMM TetraFlex application API (name, capabilities, licensing) or on which third-party dispatch/tracking systems support both TetraFlex and other vendors' APIs.
- Whether LIP, status and packet data are certified on TetraFlex with the mine's terminal models: unknown (certificates unreadable).
- No source found on underground positioning over TETRA (beacon-based location) with DAMM.
