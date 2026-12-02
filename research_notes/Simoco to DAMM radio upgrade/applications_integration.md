# Application-layer and operational-systems integration: Simoco (analogue/MPT1327/DMR) to DAMM TetraFlex underground, with surface TETRA retained

Reader note on evidence quality: almost everything public on this topic is vendor material (product pages, sponsored articles, press releases). I found no independent, public case study of an underground mine replacing a Simoco system with DAMM TetraFlex, and no public document that describes a Simoco-to-TetraFlex application migration. Items under "Cited Findings" are sourced. Items under "Inferences" are my reasoning from those sources plus general practice and are not sourced. Items under "Gaps" could not be confirmed.

---

## 1. Dispatch / control room: unified console across two TETRA networks and a legacy system

### Takeaway
The documented, donor-radio-free routes into TetraFlex are DAMM's own Dispatcher and two third-party consoles confirmed on the TetraFlex API (Omnitronics omnicore via Tetra GatewayDM, and Mimer SoftRadio via TGW or AGW). Both third-party products also patch TETRA talkgroups to analogue/DMR, which makes them the practical "bridge" console for a migration. The Simoco side has an open DMR-standard console interface (AIS) on Tier III only; anything analogue or MPT1327 will realistically need donor radios or 4-wire/RoIP gateways.

### Cited Findings

**DAMM TetraFlex Dispatcher (native)**
- Sets up and monitors individual, group and broadcast calls; discreet and ambience listening; monitors up to 32 voice streams at once; GPS tracking on maps with speed, direction and history; shows infrastructure node alarms and DGNA history; runs on a separate PC anywhere on the IP backbone; built "exclusively" for TetraFlex. — [Mining Technology, TetraFlex Dispatcher](https://www.mining-technology.com/products/tetraflex-dispatcher)
- DAMM states the Dispatcher "enables communication with TETRA, DMR and Analog radios, as well as with other dispatchers and DAMM TetraFlex PTT" (this refers to DAMM's own multi-technology infrastructure, not to third-party DMR such as Simoco). — [Power Technology, DAMM TetraFlex Dispatcher](https://www.power-technology.com/products/damm-tetraflex-dispatcher/)
- Dispatcher access is governed by a dongle, plus Windows user rights and settings in the subscriber register. — [Power Technology, DAMM TetraFlex Dispatcher](https://www.power-technology.com/products/damm-tetraflex-dispatcher/)

**Omnitronics omnicore + Tetra GatewayDM (third-party, DAMM-approved)**
- Omnitronics is a certified DAMM Application Partner. — [Omnitronics, DAMM TetraFlex solutions](https://www.omnitronicsworld.com/interoperability-solutions/solutions-by-radio-vendor/dispatch-and-networking-solutions-for-damm-tetraflex/)
- Tetra GatewayDM connects through the DAMM TetraFlex API over IP; no donor radios or audio interfaces. One API connection can reach two base stations, with failover handled by DAMM. Runs as a Windows service on Windows Server 2019 or later (2025 recommended); can run as a VM but then needs a USB-over-IP device for the licence key. — [Omnitronics, Tetra GatewayDM](https://www.omnitronicsworld.com/radio-over-ip-roip/software-roip-gateways/tetra-gateway-dm-for-damm-tetraflex/)
- Features: group, broadcast and individual calls (full and half duplex); emergency alerts and emergency status messages; SDS and SDS-TL; status messages; TETRA LIP short and long location reports plotted on the omnicore map without a separate location server; radio unit IDs; from v3.0 the console alias/ID is sent to the radio. Telephone interconnect is not mentioned on the page. — [Omnitronics, Tetra GatewayDM](https://www.omnitronicsworld.com/radio-over-ip-roip/software-roip-gateways/tetra-gateway-dm-for-damm-tetraflex/)
- Capacity: up to 128 talk paths and 128 console connections in v3.0 (earlier versions 32); more than 32 talk paths needs an 8-core server. — [Omnitronics, Tetra GatewayDM](https://www.omnitronicsworld.com/radio-over-ip-roip/software-roip-gateways/tetra-gateway-dm-for-damm-tetraflex/)
- Licensing is split: the DAMM API licence and DLL come from DAMM or its distributor on a USB security key; Omnitronics supplies the gateway software and its own licence (omniKey). — [Omnitronics, Tetra GatewayDM](https://www.omnitronicsworld.com/radio-over-ip-roip/software-roip-gateways/tetra-gateway-dm-for-damm-tetraflex/)
- Patching: TETRA talkgroups can be patched to analogue, DMR, P25 and other channels on any Omnitronics gateway; patches persist if the console shuts down; gateway-only patches stay inside the gateway. — [Omnitronics, Tetra GatewayDM](https://www.omnitronicsworld.com/radio-over-ip-roip/software-roip-gateways/tetra-gateway-dm-for-damm-tetraflex/)
- Resilience: primary/secondary gateways with automatic failover; monitored talkgroups and patches carry over, but calls in progress must be re-established. — [Omnitronics, Tetra GatewayDM](https://www.omnitronicsworld.com/radio-over-ip-roip/software-roip-gateways/tetra-gateway-dm-for-damm-tetraflex/)
- Tested and approved across TetraFlex releases 7.x to 8.2; the subscriber register is uploaded to omnicore contacts and kept in sync. — [Omnitronics, Tetra GatewayDM](https://www.omnitronicsworld.com/radio-over-ip-roip/software-roip-gateways/tetra-gateway-dm-for-damm-tetraflex/)
- Omnitronics also offers a TETRA PEI interface (donor-radio route) alongside the DAMM gateway. — [Omnitronics, DAMM TetraFlex solutions](https://www.omnitronicsworld.com/interoperability-solutions/solutions-by-radio-vendor/dispatch-and-networking-solutions-for-damm-tetraflex/)

**Omnitronics on the Simoco side**
- In September 2015 Omnitronics announced integration of RediTALK and DX-Altus with Simoco DMR Tier 3 base stations; the article does not name the interface or list features. Omnitronics also offered Simoco users P25-DFSI and analogue solutions. — [Critical Comms, 24 Sep 2015](https://www.criticalcomms.com.au/content/radio-systems/news/simoco-and-omnitronics-introduce-dmr-tier-3-integration-605844215)

**Mimer SoftRadio (LS Elektronik) on DAMM**
- Two direct IP routes into TetraFlex, neither needing a fixed radio: Terminal Gateway (TGW, recommended 5–100 dispatchers, needs a separate hardware server, no dongle per PC) and Application Gateway (AGW, recommended 1–5 dispatchers, needs a DAMM dongle in every dispatcher PC and SoftRadio XL). — [LS Elektronik, Mimer Damm Tetra](https://lse.se/damm)
- AGW supports talkgroup calls, SDS, status, private calls (simplex/duplex), private SDS/status, DGNA, transmission priority levels and a list of logged-on radios. TGW supports talkgroup calls, SDS, status and emergency reception; private calls and private SDS are "under development"; no DGNA, no priority levels, no logged-on list. — [LS Elektronik, Mimer Damm Tetra](https://lse.se/damm)
- Both support crosspatch to standard radios, voice recording, and MapView positioning. DAMM private and group calls can be crosspatched to other groups, radios and phones. — [LS Elektronik, Mimer Damm Tetra](https://lse.se/damm)
- Emergency calls are shown in pink with an audible alert and take the highest priority; an incoming emergency will drop another call if no voice stream is free. — [LS Elektronik, Mimer Damm Tetra](https://lse.se/damm)
- "Damm charges for each voice stream"; if too few are ordered, calls can be missed. The AGW dongle is described as high cost, which is why AGW is recommended only for a few dispatchers. — [LS Elektronik, Mimer Damm Tetra](https://lse.se/damm); [LS Elektronik, AGW](https://lse.se/agw?hsLang=en)
- SoftRadio must be version 3.5.2.4 or higher for the Damm option. — [LS Elektronik, Mimer Damm Option 3178-81-C](https://lse.se/hubfs/3178-81-C-Mimer-Damm-Option.pdf?hsLang=en)
- Mimer X-Link cross-connects two radios back-to-back, using the PEI port on TETRA radios; receive detection is by PEI, PL, squelch or audio detect depending on radio type. On Motorola MTM radios the PEI does not expose every function, and PEI cannot be shared with another application on the same radio. — [Motorola application catalogue, Mimer X-Link](https://www.motorolasolutions.com/content/dam/msi/docs/application-catalog/3199-51-a-mimer-x-link-interface.pdf); [LS Elektronik, Motorola Tetra](https://lse.se/mtm)

**Simoco side: AIS**
- Simoco's own Tier III dispatcher needs only a PC and "the standard Simoco Xd AIS Gateway". — [Simoco Xd Dispatch brochure, DMR Association](https://dmrassociation.org/simoco/Simoco-Xd-dispatch.pdf)
- In March 2016 Catalyst Communications announced its IP|AIS Gateway connected to Simoco's Tier III DMR system over a single Ethernet link, supporting Unit ID, console pre-emption, group calling and emergency group calls, and patching to P25, SmartNet, EDACS, MDC 1200 and LTE PTT. Catalyst stated Simoco "was instrumental in developing AIS". — [Critical Communications Review, 18 Mar 2016](https://www.criticalcommunicationsreview.com/ccr/news/93872/simoco-and-catalyst-announce-dmr-tier-iii-ais-integration)

### Inferences
- The lowest-risk migration console is one third-party console that holds an API connection to the new underground TetraFlex, a connection of some kind to the surface TETRA network, and a link to the legacy Simoco system, with patches between them for the cut-over period. Omnitronics and Mimer are the two with a publicly documented TetraFlex API connection.
- How the surface TETRA network connects depends entirely on its vendor, which the brief does not state. If it is also DAMM TetraFlex, the simplest design is one TetraFlex network (or two nodes of one network) and a single API connection. If it is Motorola, Sepura/Teltronic, Hytera or Airbus, the console needs that vendor's own API licence, or donor radios on PEI. There is no open, vendor-neutral TETRA console interface comparable to DMR AIS; TETRA ISI exists for network-to-network links but I found nothing public on DAMM ISI deployments in mines.
- If the Simoco system is Tier III DMR, AIS is the open route. If it is analogue or MPT1327, expect donor mobiles with 4-wire E&M or a RoIP gateway. Donor-radio links lose individual ID, emergency flags and data unless the gateway decodes signalling.
- Patched groups across technologies usually carry voice only. Emergency status, caller ID and SDS generally do not cross a patch. Emergency procedures during the migration window should assume the alarm appears only on the system the radio is registered to.
- API voice streams are licensed per stream on DAMM. Dimension for the worst case (emergency plus routine traffic plus recorder), since Mimer explicitly warns calls are missed when streams run out.

### Gaps
- Zetron (ACOM/MAX), Frequentis, Avtec Scout, Beta 80, and Sepura/Portalify: I did not find public documentation in this research confirming a direct DAMM TetraFlex API integration for any of them. They may exist; treat as unverified and ask each vendor for a DAMM certification letter.
- DAMM's public page does not confirm whether the Dispatcher itself can patch/merge talkgroups, or whether it can hold a second, non-DAMM TETRA network.
- No public source confirms that omnicore's current DMR interface to Simoco is AIS (the 2015 announcement did not name it).
- Simoco MPT1327 console interfaces: nothing public found.

---

## 2. Voice recording / logging

### Takeaway
DAMM has a native recorder (LogServer/LogClient) and an open-to-partners Log API that streams voice, CDR and SDS to third-party recorders. A third-party gateway can also feed standard RTP to recorders such as Eventide. No mining-specific legal mandate to record radio traffic was confirmed in this research.

### Cited Findings
- The DAMM TetraFlex Voice and Data Log System has three parts: LogServer (records and stores voice, data and CDR), LogClient (retrieval and replay), and a Log API passing real-time call data to third-party logging systems. — [Mining Technology, TetraFlex Voice and Data Log System](https://mining-technology.com/products/tetraflex-voice-and-data-log-system)
- The Log API covers voice, CDR and SDS, as a real-time UDP data flow with G.711 or TETRA voice coding. — [Mining Technology, TetraFlex Voice and Data Log System](https://mining-technology.com/products/tetraflex-voice-and-data-log-system)
- The LogServer can run directly on a base station (feature set limited by controller CPU); several log servers can attach to one system, each logging separate groups or acting as a redundant server. — [Mining Technology, TetraFlex Voice and Data Log System](https://mining-technology.com/products/tetraflex-voice-and-data-log-system)
- Omnitronics Tetra GatewayDM sends talk-path audio over RTP to Eventide and other IP voice recorders, supports up to two recorders and 256 recorder endpoints, and can run as a standalone recording gateway without a console. — [Omnitronics, Tetra GatewayDM](https://www.omnitronicsworld.com/radio-over-ip-roip/software-roip-gateways/tetra-gateway-dm-for-damm-tetraflex/)
- Mimer SoftRadio lists voice recording and transcription for both DAMM gateway types, without naming recorder products or formats. — [LS Elektronik, Mimer Damm Tetra](https://lse.se/damm)
- WA's Work Health and Safety (Mines) Regulations 2022 contain r.664 (duty to prepare emergency plan), r.672 ("Communication, safe escape and refuge", underground mines) and Schedule 22 (matters to be included in an emergency plan). Only the headings were retrievable. — [WA legislation, WHS (Mines) Regulations 2022](https://www.legislation.wa.gov.au/legislation/prod/filestore.nsf/FileURL/mrdoc_46951.htm/$FILE/Work%20Health%20and%20Safety%20(Mines)%20Regulations%202022%20-%20%5B01-a0-00%5D.html)

### Inferences
- For one searchable record across both networks and the legacy system, either (a) record at the console/gateway layer, where all three systems already converge as RTP, or (b) use a multi-source recorder taking the DAMM Log API plus whatever the surface network and Simoco offer. Option (a) is simpler but only records what the gateway is monitoring; unmonitored talkgroups and radio-to-radio private calls are missed unless the native log server is also used.
- Recording at the DAMM LogServer captures everything on the underground network including individual calls and SDS, which matters for incident investigation.
- Check whether the existing recorder currently takes audio from Simoco via analogue taps or a console; those taps disappear with the base stations.

### Gaps
- No source found confirming that NICE, Red Box or Eventide hold a direct DAMM Log API certification (Eventide is confirmed only as an RTP target from the Omnitronics gateway).
- I could not retrieve the operative text of any Australian mining regulation requiring radio voice recording or setting retention periods. In practice recording is driven by incident-investigation needs and site procedures; the report writer should not state a legal mandate without checking the jurisdiction's regulations and the site's safety management system.
- Jurisdiction of the mine is not stated in the brief.

---

## 3. Telephony, paging/PA and emergency broadcast

### Takeaway
DAMM advertises a Voice Gateway for third-party voice connections, and consoles can crosspatch phones to talkgroups, but public detail on DAMM's SIP/PABX behaviour is thin. Mine-specific paging and PA integration into TetraFlex is not publicly documented.

### Cited Findings
- DAMM lists a TetraFlex API, Packet Data Gateway, Voice Gateway and Logging API as the gateways for connecting third-party or customised applications. — [Critical Communications Review, DAMM TetraFlex Voice and Data Log System](https://www.criticalcommunicationsreview.com/p25/company/solution/100589/damm-tetraflex-voice-and-data-log-system)
- Mimer SoftRadio can crosspatch DAMM private and group calls to phones and intercoms handled in the same console. — [LS Elektronik, Mimer Damm Tetra](https://lse.se/damm)
- Up to 128 omnicore consoles share each DAMM talk path over SIP and RTP (this is console-to-gateway SIP, not a PABX trunk). — [Omnitronics, Tetra GatewayDM](https://www.omnitronicsworld.com/radio-over-ip-roip/software-roip-gateways/tetra-gateway-dm-for-damm-tetraflex/)
- The Omnitronics GatewayDM page does not mention telephone interconnect. — [Omnitronics, Tetra GatewayDM](https://www.omnitronicsworld.com/radio-over-ip-roip/software-roip-gateways/tetra-gateway-dm-for-damm-tetraflex/)

### Inferences
- Existing integrations to audit before cut-over: PABX tie-lines or SIP trunks into the Simoco system, radio-to-phone dialling plans, any DTMF or selcall-triggered PA/siren activation, and any "all-call" emergency broadcast that today keys every Simoco channel at once. Each needs an explicit TETRA equivalent (broadcast call, emergency group, or console-initiated patch).
- A site-wide emergency announcement must reach both TETRA networks and any remaining legacy users during migration. The console patch or a multi-select transmit is the usual mechanism; test it under load because it consumes one voice stream per target.
- TETRA individual duplex calls behave like phone calls and suit PABX interconnect better than conventional channels did, but numbering plans (ISSI ranges vs extension ranges) need designing up front.

### Gaps
- DAMM Voice Gateway specifics (SIP trunk vs registration, codec support, DTMF handling, concurrent call licensing) were not found in public sources.
- No public documentation found for integration between TetraFlex and mine PA/paging products.
- Simoco telephone interconnect configuration at the site is unknown.

---

## 4. Data and safety applications riding on or alongside the mine radio

### Takeaway
The biggest hidden risk is not TETRA itself but what else rides on the legacy leaky feeder: tag readers, narrowband data modems, Ethernet-over-leaky-feeder and amplifier diagnostics are commonly carried on the same cable and head-end. Changing band, amplifiers or head-end can silently remove them. Modern tracking, blasting and fleet systems mostly run on Ethernet/Wi-Fi/LTE and are independent of the voice radio.

### Cited Findings

**Leaky feeder as a shared data bearer**
- Becker's Smartcom VHF leaky feeder supports narrowband radio modems giving a 9,600 bps fixed or mobile data connection across the whole leaky feeder coverage area, described as especially useful with Becker's tagging and tracking system; it also has Ethernet capabilities. — [Mining Weekly, 4 Apr 2014](https://www.miningweekly.com/article/improved-underground-communication-system-introduced-to-local-market-2014-04-04)
- Becker smartethernet (April 2021) is Ethernet over leaky feeder that "works with existing leaky feeder infrastructure": a Controller (SC-200), E-Points (SE-200) with up to four Ethernet ports each, and an amplifier with integrated Ethernet repeater (RNG-AMP-RE). The only application named is IP cameras; no frequencies or data rates given. — [International Mining, 15 Apr 2021](https://im-mining.com/?p=75572)
- Tunnel Radio's MineAx design carries both voice and tracking on a single leaky feeder cable, including cable installed by other vendors. — [Mining Monthly](https://www.miningmonthly.com/markets/international-coal-news/1279126/tunnel-green-light-mineax)
- A West Virginia state review notes leaky-feeder-based tracking gives only last-known zone, not pinpoint location, and that damage to cable or amplifiers may disrupt service. — [WV Office of Miners' Health Safety and Training, Appendix B](https://minesafety.wv.gov/PDFs/communications/Additional%20Documents/Appendix_B_Existing_Mine_Comm_and_Track_Tech.pdf)

**Tracking and emergency warning independent of the voice radio**
- MST Global states its tracking solutions operate on existing MST Wi-Fi infrastructure, with no additional tracking hardware. — [MST Global, Safety & Tracking](https://mstglobal.com/technology/safety-tracking/)
- MST describes PED as a through-the-earth (TTE) emergency messaging system, and (vendor claim) the only proven TTE system in active use across global mining. — [MST Global, Safety & Tracking](https://mstglobal.com/technology/safety-tracking/)
- ImPact was presented by MST as a higher-bandwidth alternative to leaky feeder, complementary to PED. — [Mining Monthly, MST's growing presence](https://www.miningmonthly.com/international-coal-news/news/1279761/msts-growing-presence)

**Centralised blasting**
- Dyno Nobel's BlastWeb case study states Ethernet was chosen as the primary medium "rather than conventional modems or RF Leaky Feeder" for robustness; BlastWeb documentation lists Wi-Fi, Ethernet, copper, fibre and leaky feeder as compatible backbones. — [Dyno Nobel, Centralised blasting systems paper](https://www.dynonobel.com:443/apac/~/media/Files/Dyno/ResourceHub/Case%20Studies%20and%20Abstracts/Centralised%20blasting%20systems%20An%20approach%20to%20safety%20functionality%20and%20efficiency.pdf); [Dyno Nobel, BlastWeb](https://www.dynonobel.com/blastweb)
- Orica's ORBS is described as a network-enabled blasting system for remote initiation from a central location using the mine's underground LAN. — [Orica, ORBS](https://www.orica.com/en/blasting-solutions/initiating-systems/electronic-blasting-systems/orbs)

**TETRA-native safety and location features**
- Sepura markets SC Series TETRA radios for mining with Man-Down and Lone Worker, integrated GNSS, DMO, gateway and DMO-repeater operation, and AppSPACE applications (SmartView for locating people, AutoMate for task automation) that can send data over TETRA, Wi-Fi and Bluetooth. Sponsored content; no mines or integrators named. — [Critical Comms, 13 Sep 2024](https://www.criticalcomms.com.au/content/radio-systems/sponsored/keeping-mine-sites-connected-how-vhf-is-redefining-communication-standards-in-mining-277103585)
- The same article says VHF TETRA (136–174 MHz) works in tunnels via leaky feeder and can consolidate above- and below-ground networks; it does not claim reuse of an existing leaky feeder. — [Critical Comms, 13 Sep 2024](https://www.criticalcomms.com.au/content/radio-systems/sponsored/keeping-mine-sites-connected-how-vhf-is-redefining-communication-standards-in-mining-277103585)
- Third-party consoles can display TETRA LIP location reports from TetraFlex directly (omnicore map; Mimer MapView). — [Omnitronics, Tetra GatewayDM](https://www.omnitronicsworld.com/radio-over-ip-roip/software-roip-gateways/tetra-gateway-dm-for-damm-tetraflex/); [LS Elektronik, Mimer Damm Tetra](https://lse.se/damm)

**SCADA / telemetry over TETRA**
- DAMM's mining material lists SCADA and telemetry as supported via TetraFlex data services, without implementation detail. — [DAMM, TetraFlex for Mining (SlideShare)](https://www.slideshare.net/slideshow/tetraflex-for-mining-web-version/16395147)
- Piciorgros TMO-100 is a TETRA data modem for telemetry and SCADA supporting SDS-based transfer, Packet Data (IP), Multi-Slot Packet Data and a Secondary Control Channel, with LZ77 compression for SDS; it sets up the PPP context and IP link itself with no commands needed from the PLC. — [TMO-100 user manual](https://www.manualslib.com/manual/1359248/Tetra-Tmo-100.html); [Critical Communications Review, TMO-100](https://www.criticalcommunicationsreview.com/ccr/company/solution/12449/tmo-100-universal-tetra-modem-voice)

**DAMM in mining (surface)**
- Fortescue Metals Group implemented DAMM TetraFlex across its WA mine, rail and port operations (Port Hedland, Christmas Creek, Solomon). This is a surface deployment. — [Mining Technology, DAMM press release](https://www.mining-technology.com/contractors/communications/damm/pressreleases/pressfmg-tetraflex)

### Inferences
- Pre-cut-over audit list for the existing leaky feeder: tag readers powered from or backhauled over the cable; narrowband telemetry modems (pump, fan, sump level, gas monitoring); Ethernet-over-leaky-feeder nodes; amplifier diagnostics/pilot tones reporting to a head-end monitoring package; any blasting system configured to use leaky feeder as a bearer; PED or other warning systems sharing head-end racks or power. Each needs a named owner and a tested alternative bearer before the Simoco head-end is switched off.
- If the leaky feeder cable is retained but the band changes (e.g. VHF Simoco to UHF 400 MHz TETRA), existing bidirectional amplifiers are band-specific and will be replaced; any in-line tag reader or data module tied to those amplifiers goes with them. If the new system is VHF TETRA, more may be reusable, but TETRA's TDMA duplex spacing and amplifier linearity requirements still need engineering confirmation (RF scope, outside this note).
- GPS/LIP only works on surface. Underground "location" over TETRA needs beacon-based positioning (terminal vendor specific, e.g. BLE beacons read by the radio) or stays on the separate tracking system. The surface and underground location feeds will be two different sources that the dispatch map has to merge.
- Man-down and emergency-button workflows change: on TETRA the emergency call pre-empts and can open the microphone (hot mic) to a configured emergency group; the destination group, who is in it, and which console alarms are all configuration decisions that must be reflected in the emergency response plan.
- Stench gas release, PED and similar evacuation systems are normally independent of the voice radio, but the trigger procedure often involves a radio broadcast in parallel. Confirm the new broadcast method reaches every talkgroup.
- Fleet management (Modular DISPATCH, Wenco, MineStar, Pitram, OptiMine, Mobilaris), proximity detection, tele-remote and autonomy run on Wi-Fi/LTE/proprietary links. The usual radio touchpoint is voice only (operators calling the controller) and occasionally Pitram-style voice data capture by a control-room operator listening to radio, which depends on talkgroup design, not a data interface.

### Gaps
- No public source found for any direct data integration between DAMM TetraFlex and Modular DISPATCH, Wenco, MineStar, Pitram, OptiMine or Mobilaris. Do not assume one exists.
- PBE Group: a search summary indicated PBE's MineBoss monitors tagging/tracking and leaky feeder systems and that a PBE BDA-4 amplifier houses an underground tag reader inside the amplifier, which would be direct evidence that replacing amplifiers removes tag readers. I could not tie this to a specific fetched page; verify with PBE before citing.
- A NIOSH study measuring roughly 28 kbps average for a data radio on an existing leaky feeder appeared in search results, but I did not open the report; treat as unverified.
- No public underground TETRA case study with integration detail was found for LKAB, Boliden or KGHM in this research.
- No public source found describing blast initiation systems that depend on a Simoco-specific interface.
- Proximity detection/collision avoidance integration with TETRA: nothing found; believed independent.

---

## 5. TETRA terminal data interfaces and throughput

### Takeaway
TETRA Release 1 is a low-rate bearer: a few kbit/s per slot in practice. It suits status, short telemetry polls, SDS and location reports. Anything involving video, bulk files, tele-remote or fleet management data belongs on Wi-Fi/LTE.

### Cited Findings
- TETRA Release 1 gives 7.2 kbit/s per timeslot unprotected using π/4-DQPSK in a 25 kHz channel; with the highest-protection coding one slot yields 2.4 kbit/s. — [Rohde & Schwarz, TETRA brochure](https://scdn.rohde-schwarz.com/ur/pws/dl_downloads/dl_common_library/dl_brochures_and_datasheets/pdf_1/Tetra_e.pdf)
- Four slots give a maximum of 28.8 kbit/s unprotected (gross channel rate 36 kbit/s). — [Rohde & Schwarz, TETRA brochure](https://scdn.rohde-schwarz.com/ur/pws/dl_downloads/dl_common_library/dl_brochures_and_datasheets/pdf_1/Tetra_e.pdf)
- A typical rate in real conditions is about 16 kbit/s per 25 kHz radio channel; with TEDS up to 134 kbit/s per slot is possible at 150 kHz bandwidth, over 500 kbit/s with four slots. — [BAKOM (Swiss regulator) TETRA factsheet](https://www.bakom.admin.ch/dam/bakom/en/dokumente/faktenblatt_tetra.pdf.download.pdf/factsheet.pdf)
- TEDS supports 25, 50, 100 and 150 kHz channels with user rates from roughly 10 to 500 kbps depending on modulation and bandwidth. — [Electronics Notes, TETRA 2 TEDS](https://www.electronics-notes.com/articles/connectivity/private-land-mobile-radio-pmr-lmr/tetra-2-teds.php)
- The PEI (Peripheral Equipment Interface) is standardised by ETSI as part 5 of the TETRA V+D standard (TS/EN 100/300 392-5). — [ETSI TS 100 392-5](https://www.etsi.org/deliver/etsi_ts/100300_100399/10039205/02.06.01_60/ts_10039205v020601p.pdf)
- The TetraFlex system is supplied with Packet Data Gateways supporting IP communication between TETRA mobiles and attached units. — [DAMM system brochure (Issuu)](https://issuu.com/vhfgroup/docs/damm_system_bro_eng)
- Piciorgros TMO-100 supports both SDS and packet data including multi-slot packet data on TETRA infrastructures. — [TMO-100 user manual](https://www.manualslib.com/manual/1359248/Tetra-Tmo-100.html)
- Vendors implement PEI unevenly: on Motorola MTM mobiles the PEI does not cover all functions and cannot be shared between applications. — [LS Elektronik, Motorola Tetra](https://lse.se/mtm)

### Inferences
- Planning figure for single-slot packet data with normal protection is roughly 3–5 kbit/s of usable throughput after coding and protocol overhead; this sits between the 2.4 and 7.2 kbit/s endpoints above but I have no single source for the "3–7 kbps" range in the brief.
- SDS and status ride the main control channel. Heavy SDS polling (location reports from many radios, SCADA over SDS) competes with call set-up signalling. Underground sites with one or two carriers have little headroom, so set LIP reporting intervals conservatively and prefer packet data or a secondary control channel for telemetry.
- Feasible on TETRA: status messages, SDS text, man-down/emergency alarms, low-rate Modbus/DNP3 polling of pumps and fans with timeouts of several seconds, beacon-based location reports. Not feasible: video, tele-remote, fleet management telemetry, bulk file transfer, software updates.
- Any legacy device that used a serial modem into a Simoco mobile (e.g. 1200/9600 bps FFSK or MPT1327 data) needs replacing with a TETRA modem such as a Piciorgros unit, and the SCADA master's timeouts retuned.

### Gaps
- Whether the planned TetraFlex underground system will be licensed for multi-slot packet data or TEDS is unknown; TEDS needs wider channels that are unlikely to be practical on a leaky feeder.
- No public measured throughput for Piciorgros on DAMM TetraFlex was found.
- A source snippet said SCADA via a packet data gateway is about 50% faster than radio-to-radio, and suggested about 3 s polling timeouts; I could not verify the originating document.

---

## 6. DAMM APIs and application ecosystem versus Simoco interfaces

### Takeaway
DAMM's interfaces are documented-to-partners rather than open standards: a licensed API (DLL plus USB dongle), a Log API, a Packet Data Gateway and a Voice Gateway. Simoco Tier III offers the DMR Association's AIS, which is a published multi-vendor standard. Existing integrations cannot simply be "re-pointed"; each needs an application vendor who already holds a DAMM integration, or a rewrite.

### Cited Findings
- DAMM lists four integration points: TetraFlex API, Packet Data Gateway, Voice Gateway and Logging API. — [Critical Communications Review, DAMM TetraFlex Voice and Data Log System](https://www.criticalcommunicationsreview.com/p25/company/solution/100589/damm-tetraflex-voice-and-data-log-system)
- The TetraFlex API is licensed by DAMM on a USB security key and delivered as a DLL; the application vendor separately licenses its own software. — [Omnitronics, Tetra GatewayDM](https://www.omnitronicsworld.com/radio-over-ip-roip/software-roip-gateways/tetra-gateway-dm-for-damm-tetraflex/)
- DAMM charges per voice stream on the Application Gateway; a dongle per dispatcher PC determines how many simultaneous voice streams that operator can use. — [LS Elektronik, AGW](https://lse.se/agw?hsLang=en)
- DAMM runs an application partner programme; Omnitronics is a certified DAMM Application Partner and omnicore is a DAMM-approved application. — [Omnitronics, DAMM TetraFlex solutions](https://www.omnitronicsworld.com/interoperability-solutions/solutions-by-radio-vendor/dispatch-and-networking-solutions-for-damm-tetraflex/)
- Third-party gateways track DAMM software versions: Omnitronics lists approval from TetraFlex 7.x to 8.2 and issued a specific release for 8.02. — [Omnitronics, Tetra GatewayDM](https://www.omnitronicsworld.com/radio-over-ip-roip/software-roip-gateways/tetra-gateway-dm-for-damm-tetraflex/); [Omnitronics, new DAMM gateway release](https://www.omnitronicsworld.com/omnitronics-is-pleased-to-announce-the-release-of-their-new-damm-tetra-gateway/)
- DAMM describes TetraFlex as 100% IP-based with an open API for third-party integration. — [DAMM, TetraFlex for Mining (SlideShare)](https://www.slideshare.net/slideshow/tetraflex-for-mining-web-version/16395147)
- Simoco Xd Tier III exposes the DMR AIS through a "standard Simoco Xd AIS Gateway"; Catalyst integrated to it over one Ethernet link. — [Simoco Xd Dispatch brochure](https://dmrassociation.org/simoco/Simoco-Xd-dispatch.pdf); [Critical Communications Review, 18 Mar 2016](https://www.criticalcommunicationsreview.com/ccr/news/93872/simoco-and-catalyst-announce-dmr-tier-iii-ais-integration)

### Inferences
- Open standards in this stack: TETRA air interface, PEI (ETSI 392-5), SDS/SDS-TL, LIP, packet data (IP), SIP/RTP at the console and recorder edges, and DMR AIS on the Simoco Tier III side. Proprietary or licence-gated: the TetraFlex API, Log API, DAMM dongles, terminal vendors' programming tools and on-radio app environments (e.g. Sepura AppSPACE), and beacon-based indoor location formats.
- "DAMM calls the API open" means published to licensed partners, not a public standard. A DAMM software upgrade can break a third-party integration until the partner recertifies, so pin TetraFlex versions in the support contract and require the console/recorder vendor to commit to version tracking.
- For every existing Simoco integration, record: interface type (AIS, serial modem, 4-wire audio, SNMP, proprietary), what data crosses it, and who owns it. Map each to one of four TETRA targets: TetraFlex API (through a certified partner), Packet Data Gateway (IP devices), PEI on a fixed terminal (lowest cost, lowest function), or "move off radio entirely".

### Gaps
- No public DAMM price list or licence model beyond "per voice stream" and "dongle".
- I found no public catalogue of all DAMM-certified third-party applications.
- Simoco's SNMP/NMS and any data API beyond AIS: nothing public found. Simoco product names such as Velocity/Pulse could not be confirmed as having documented integration APIs.

---

## 7. Subscriber / terminal management

### Takeaway
TETRA terminals are multi-vendor on a DAMM network, which is a real benefit, but every vendor brings its own programming tool, OTAP mechanism, accessories and batteries. Fleet-wide wireless programming is available from some vendors and usually runs over Wi-Fi, not the TETRA bearer.

### Cited Findings
- Sepura OTAP for SC Series radios is managed from Radio Manager and runs over a trusted Wi-Fi network; it can update configuration, phonebook, talkgroups, feature licences and AppSPACE apps for the whole fleet or groups at a set time. Downloads run in the background; the user installs at next power-off. Suggested mining use: vehicles updated overnight while parked, handhelds at end of shift. Sponsored content. — [Critical Comms, 1 Dec 2020](https://www.criticalcomms.com.au/content/radio-systems/sponsored/wireless-programming-to-support-critical-communications-for-mining-1440325895)
- Sepura RadioAsset provides fleet asset data (software versions, battery manufacture dates, audits). — [Critical Comms, 13 Sep 2024](https://www.criticalcomms.com.au/content/radio-systems/sponsored/keeping-mine-sites-connected-how-vhf-is-redefining-communication-standards-in-mining-277103585)
- Motorola's integrated Terminal Management (iTM) automates TETRA radio programming and keeps a database of configuration, features and programming status across the fleet. — [Motorola Solutions, iTM](https://www.motorolasolutions.com/en_xu/application-catalog/itm.html)
- ETSI TR 102 021-11 sets out TETRA over-the-air management requirements (programming, phonebook and parameter management, firmware over the air, key management). — [ETSI TR 102 021-11](https://www.etsi.org/deliver/etsi_tr/102000_102099/10202111/01.01.01_60/tr_10202111v010101p.pdf)
- The TetraFlex subscriber register is exposed to third-party consoles and stays synchronised. — [Omnitronics, Tetra GatewayDM](https://www.omnitronicsworld.com/radio-over-ip-roip/software-roip-gateways/tetra-gateway-dm-for-damm-tetraflex/)
- DGNA (dynamic regrouping) is available through DAMM's Dispatcher and through Mimer's AGW route, but not Mimer's TGW route. — [Mining Technology, TetraFlex Dispatcher](https://www.mining-technology.com/products/tetraflex-dispatcher); [LS Elektronik, Mimer Damm Tetra](https://lse.se/damm)
- Sepura SC Series mining claims include magnetic shielding against metal dust, haptics for gloved use, and Bluetooth/Wi-Fi alongside TETRA. — [Critical Comms, 13 Sep 2024](https://www.criticalcomms.com.au/content/radio-systems/sponsored/keeping-mine-sites-connected-how-vhf-is-redefining-communication-standards-in-mining-277103585)

### Inferences
- If the surface TETRA network already uses one terminal brand, standardising underground on the same brand halves the tooling, spares, chargers and training burden and lets one radio roam both networks (subject to both networks being programmed and, ideally, sharing an MCC/MNC or having migration set up).
- Temporary disable (stun) and permanent disable (kill) are standard TETRA security features invoked from network management or dispatch; permanent disable generally requires authentication to be in use. Lost-radio procedure should be rewritten around this, since Simoco analogue radios had no equivalent beyond selcall stun.
- A full fleet change means new chargers (vehicle and multi-bay), batteries, remote speaker mics, earpieces under hearing protection, and vehicle antennas (different band unless VHF TETRA). Hazardous-area (IS/ATEX/IECEx) certification covers the radio plus specific batteries and accessories as a system; mixing legacy accessories invalidates it. Bluetooth accessories in hazardous areas need their own certification.
- Wi-Fi OTAP needs approved Wi-Fi at the places radios rest (lamp room, crib rooms, workshop, vehicle park-up).

### Gaps
- No public source retrieved for DAMM's specific stun/kill procedure or its Network Management subscriber features.
- Hytera TETRA programming/OTAP tooling: no results found in this research.
- Which terminal vendors' radios are IOP-certified against the current TetraFlex release was not checked; request current TCCA IOP certificates.
- No public information on which terminals the mine's surface TETRA network uses.

---

## 8. Operational change: training, procedures, regulator evidence

### Takeaway
The technology change is also a behaviour change. Users move from "pick a channel and talk" to trunked talkgroups with call set-up, queuing, pre-emptive emergency calls and a separate direct mode. Procedures, the emergency plan and the evidence trail need rewriting, and the WA mines regulations (if WA applies) tie communications to the emergency plan.

### Cited Findings
- WA WHS (Mines) Regulations 2022: r.664 requires an emergency plan; r.672 is titled "Communication, safe escape and refuge" (underground mines); Schedule 22 lists matters to be included in the emergency plan. Operative text was not retrieved. — [WA legislation, WHS (Mines) Regulations 2022](https://www.legislation.wa.gov.au/legislation/prod/filestore.nsf/FileURL/mrdoc_46951.htm/$FILE/Work%20Health%20and%20Safety%20(Mines)%20Regulations%202022%20-%20%5B01-a0-00%5D.html)
- WA has an approved Code of Practice on emergency management for WA mines under s.274 of the WHS Act 2020, whose contents include a communication strategy section. — [Business.gov.au ABLIS listing](https://ablis.business.gov.au/service/wa/emergency-management-for-western-australian-mines-/47343); [WA consultation draft](https://safetyline.wa.gov.au/wp-content/uploads/Public-consultation_Code-of-Practice_Emergency-management-for-Western-Australian-mines.docx)
- TETRA radios offer trunked mode (TMO), direct mode (DMO), gateway and DMO-repeater operation, which Sepura promotes for filling coverage dead spots in mines. — [Critical Comms, 13 Sep 2024](https://www.criticalcomms.com.au/content/radio-systems/sponsored/keeping-mine-sites-connected-how-vhf-is-redefining-communication-standards-in-mining-277103585)
- In a console with limited voice streams, an emergency call drops another call to get through. — [LS Elektronik, Mimer Damm Tetra](https://lse.se/damm)
- Mismatched radio configurations across a fleet cause operational problems; synchronised updates are the suggested mitigation. — [Critical Comms, 1 Dec 2020](https://www.criticalcomms.com.au/content/radio-systems/sponsored/wireless-programming-to-support-critical-communications-for-mining-1440325895)

### Inferences
- Training topics that differ from conventional Simoco use: wait for the grant tone before speaking; a busy/queue tone means wait, not retry; late entry; talkgroup scanning and priority; individual (private) and telephone calls; what the emergency button does and to whom; what "no service" looks like and when to switch to DMO; DMO has no dispatcher and no recording unless a gateway is in range.
- A fleet map (talkgroup plan) replaces the channel plan. Keep names familiar (same names as the old channels where possible) and keep the emergency behaviour identical on both TETRA networks so a radio's red button means the same thing above and below ground.
- Evidence a regulator or auditor would expect for a change to a safety-critical communication system: formal change management record and risk assessment; updated emergency plan and communication procedures; coverage and function test results (including emergency call, broadcast, patch, recording playback, and tracking/tag reader continuity); training and competency records; a parallel-running period with a rollback plan; and confirmation that evacuation warning systems were unaffected or re-verified.
- Run a full emergency exercise on the new system before retiring the Simoco head-end.

### Gaps
- Operative wording of WA r.672 and Schedule 22 was not retrieved; the report writer should read them directly, and confirm the mine's jurisdiction (NSW and Queensland have different regulations, with coal subject to stricter rules).
- No public regulator guidance specific to migrating mine radio systems was found.
- No published lessons-learned from a comparable underground migration were found.
