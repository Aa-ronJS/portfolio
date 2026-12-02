# Simoco to DAMM: the solution design

This turns the research report (`Simoco to DAMM radio upgrade.md`) into a design. Where the research had a sourced fact, this relies on it. Everything else here is engineering judgement and is a proposal to be proven in test, not confirmed capability. Four site facts are still unknown (surface vendor, Simoco technology, feeder band, coal or hard rock), so each is resolved below as a rule: "if X, build Y".

## 0. Applied to Olympic Dam

The site is BHP's Olympic Dam in South Australia: a very large hard-rock (copper, uranium, gold, silver) underground mine with surface processing. That settles two of the four unknowns and narrows a third.

- **Hard rock, so the coal branch is dropped.** No Group I explosion-protection constraint on terminals or infrastructure. Standard TETRA terminals and IP65 hardware serve, with the usual RF hazard assessment near explosives and charging areas.
- **South Australia, so the regulation is Chapter 10 (Mines) of the Work Health and Safety Regulations 2012 (SA)**, in force since 1 January 2014 and regulated by SafeWork SA. It is risk-based like the WA rules the research read: an emergency plan with extra underground requirements (escape, refuge, Schedule 22 matters), no prescribed radio technology or availability figure. The operative text was not read; confirm against the current consolidated version. ([Hunt & Hunt](https://www.hunthunt.com.au/insights/new-work-health-and-safety-mines-regulations-for-south-australia), [SafeWork SA](https://safework.sa.gov.au/industry/mining-and-quarrying/mine-emergency))
- **Surface vendor: probably DAMM, unconfirmed.** Nothing public names Olympic Dam's surface TETRA vendor. But a BHP job advertisement for a Digital Radio Systems Specialist asks for experience with "DAMM, TETRA and Motorola P25 radio systems" ([BHP careers](https://careers.bhp.com/job/Digital-Radio-Systems-Specialist-TROC-24x7/1342563600)), so BHP already runs DAMM somewhere, and choosing DAMM for underground fits a surface network that is already TetraFlex. If so, this is the best case in section 1: **extend the existing network underground, no bridge, no portal seam.** Check this first; it is one phone call.
- **Scale changes the build, not the design.** A mine this size means dozens of underground nodes, so the short-cascade feeder rule (section 5) and PTP timing over the fibre matter more, the migration by user group takes months, and the feeder audit is a project in its own right.
- **One site-specific audit item.** An old forum post by a site control engineer (about 2002, when WMC owned the mine) says the underground automated trains were controlled over the leaky feeder ([control.com](https://control.com/forums/threads/underground-trains.839/)). That is two decades old and may no longer be true, but it is exactly the kind of non-voice service section 5 warns about. Confirm what train control, tele-remote and telemetry still ride on the feeder before any amplifier is touched.
- **Broadband:** the research found no confirmed public detail on LTE or 5G underground at Olympic Dam. Whatever exists, voice stays on TETRA and the new fibre and node power are sized so broadband can share them.

Still unknown and still deciding the design: which Simoco technology is underground (section 4) and the feeder band (section 5).

## 1. The decision that solves most of it: one network, not two

The research showed that TETRA terminals work across vendors but TETRA networks do not join cleanly. So the design uses the part that works and avoids the part that does not:

**DAMM TetraFlex becomes the single network for the whole site, surface and underground. The existing surface TETRA radios are kept and re-provisioned onto it. The old surface infrastructure is retired, not bridged permanently.**

- The portal seam disappears: one subscriber register, one key set, one fleet map, one dispatcher view, normal cell handover at the portal.
- The asset worth keeping on the surface is the terminal fleet, not the base stations, and terminals are the thing TETRA interoperability certification actually covers.
- A bridge between the two TETRA networks exists only during transition, and only for a handful of talkgroups.

Rules by surface vendor:

| Surface network is | Build |
|---|---|
| DAMM TetraFlex | Add underground nodes to the existing network. No bridge at all. |
| Another vendor, small (1–4 sites) | Overlay DAMM nodes at the surface sites, move surface radios across by user group, switch the old infrastructure off. Transitional bridge only. |
| Another vendor, large or owned by someone else (rail, port, a shared regional network) | Two networks are unavoidable. Use the limited-join design in section 3 and move the boundary off the portal by putting a DAMM node on the surface at the portal and workshop areas. |

Conditions that must hold for the single-network plan, each a go/no-go check:

1. The surface radios' band matches a sub-band DAMM can supply and the regulator will license (410–430 or 450–470 MHz; 380–400 MHz is not available in Australia).
2. Each surface radio model and firmware passes the mine's own feature list on the DAMM release being bought (section 7). A certificate for a similar pairing is a shortlist, not a pass.
3. The radios' encryption algorithm, fixed at purchase, is one DAMM supports. If the fleet is TEA1, treat the air interface as unprotected and protect telemetry above the radio layer.
4. The surface radios can be reprogrammed by someone holding that vendor's programming tool and the existing codeplugs.

If condition 1 or 3 fails, the surface fleet is replaced on its normal refresh cycle and the two-network design applies until then.

## 2. Underground architecture

- **Base stations:** DAMM BS422 nodes at level accesses and the portal, on a fibre ring with two diverse paths to surface (decline and shaft where both exist). Two carriers at the busiest nodes, one elsewhere; size from measured peak traffic on the Simoco system plus 30%.
- **Core:** no central switch to protect. Put the gateways (dispatcher, voice, logging, application) on two servers in two locations so losing the control room does not lose the network.
- **Timing:** GNSS grandmaster on surface, PTP over PTP-aware switches underground, a second grandmaster on the other fibre path.
- **Fallback, in order:** isolated node keeps local group calls and the emergency group; then direct mode on one mine-wide emergency channel, with direct-mode repeaters fixed at refuge chambers and crib rooms; then the mine's independent non-radio channel (fixed phones or through-the-earth paging). The third layer must exist before the Simoco system is switched off, because during migration Simoco is the diverse path.
- **Power:** battery at every node sized to the refuge chamber duration in the emergency plan, not a vendor default. A BS422 at 25 W draws about 150 W, so 36 hours is about 5.4 kWh per node plus amplifier load.
- **Coal only:** nodes and amplifiers in the non-hazardous zone or certified enclosures, RF into the hazardous zone held below the Group I threshold with all carriers summed, and terminals from the IECEx Group I list (the Hytera PT890Ex is the one model the research confirmed with both a Group I marking and a 2024 DAMM certificate).

## 3. If two TETRA networks must remain: the limited join

- Bridge **four to six talkgroups only**: site emergency, mine control, surface–underground logistics, mine rescue, maintenance call-out. One donor modem each, plus one spare, on two bridge units in two locations.
- Same radio identity and the same group numbers on both networks; donor radios in their own reserved number range.
- **One emergency behaviour on both networks:** the red button makes an emergency call to one fixed group that is permanently bridged and always monitored at mine control.
- Radios that cross the portal carry both networks with automatic network selection. Underground-only and surface-only radios carry one.
- Telemetry devices are pinned to one network.
- Dispatch and recording sit at a console layer connected natively to both, so the control room is never dependent on the bridge.

Accept in writing that private calls, caller identity, priority and data may not cross, and test exactly what does.

## 4. The Simoco seam during migration

| Simoco system is | Bridge |
|---|---|
| Analogue conventional | Run the analogue channels on the DAMM hardware itself, so old radios keep working on the new infrastructure while users swap. No bridge needed. |
| DMR Tier III (Xd) | A third-party console connected to Simoco through its AIS gateway and to DAMM through the TetraFlex API (Omnitronics is documented on both). Patch the same four to six groups. Do not plan on Simoco radios registering on DAMM's DMR mode; no certificate exists. |
| DMR Tier II | Console with donor radios on the Simoco side. |
| MPT 1327 | Donor mobiles into the DAMM Group Bridge. Voice only; all signalling is lost. |

In every case: mine control, mine rescue, supervisors' vehicles and refuge chambers are **dual-fitted** with both radios for the whole migration, because an emergency alarm must be assumed to appear only on the system the radio is on. Order DAMM voice-stream licences for emergency plus routine plus recorder at the same time; too few means missed calls.

## 5. RF plant

| Existing feeder | Build |
|---|---|
| UHF | Keep the cable and passives after a sweep test. Replace every line amplifier with a linear, TETRA-rated one. Re-cut the feeder into short sections of **no more than four amplifiers**, each fed from a base station or fibre remote, instead of one long chain. Check duplexer passbands against the licensed sub-band. |
| VHF | Rebuild the active plant for UHF (new amplifiers at roughly 250–350 m, new head-end, sweep-test the cable at 400 MHz before committing to reuse it). Do not choose VHF TETRA to save the plant: it would put underground radios in a different band from the surface fleet and recreate the seam this design removes. |

Before any amplifier is removed, complete the **feeder audit**: tag readers, telemetry modems (pumps, fans, gas), Ethernet-over-feeder, amplifier diagnostics, blasting bearer, sirens and tone-triggered alarms, PABX tie-lines. Each gets an owner and a tested replacement path, by default onto the new fibre. This is the item most likely to cause an unplanned outage.

Licensing: engage an accredited person first, ask for underground carriers in the same sub-band as the surface licences, one frequency plan for the site, licences in the mine's name, and keep the Simoco licences until decommissioning.

Broadband readiness: spare single-mode cores to every node, radiating cable and passives rated beyond 400 MHz where new, and node power and space for a second radio.

## 6. Cutover sequence

1. **Establish the facts** (2–4 weeks): the four unknowns, feeder audit, traffic measurement, surface radio models and firmware, encryption algorithm, licences held.
2. **Vendor answers in writing:** bridge mechanism and limits, supported encryption, same-frequency operation in TETRA mode, isolated-node feature set, an underground reference site. No order before these.
3. **Factory test** against section 7.
4. **Build without switching:** fibre, nodes, console, recorder, bridge. Trial one feeder section carrying old and new together.
5. **Bridge live** before the first user moves. Dual-fit the critical users.
6. **Migrate by user group**, not by level, since crews move through every level. Mine rescue and control first, then one production crew as pilot, then the rest.
7. **Surface radios across** by user group, with the overlay nodes live.
8. **Soak** four weeks on live traffic, then a full emergency exercise including a simulated cable cut and power loss.
9. **Only then** switch off Simoco and the old surface infrastructure. Until that day they stay powered, licensed and with handsets on the shelf. That is the rollback.

Regulatory record kept throughout: change record, risk assessment, updated emergency plan and communication drawings, coverage and function results, training records.

## 7. Acceptance tests that decide pass or fail

Test the seams and the failures, with the mine's own radios:

- Every terminal model and firmware: registration, group call, emergency call, private call, SDS, status, authentication, encryption, late entry, scanning.
- A radio crossing the portal mid-call in both directions; measure the gap.
- Emergency button from every area and, during migration, from each system; where it shows and how fast.
- Each bridged group in both directions; what identity and priority arrive.
- One node isolated from the network; what still works.
- One fibre path cut; one feeder cut; mains off until battery end.
- Direct mode between two radios in a decline, a stope and a refuge chamber.
- Coverage walk test with thresholds set from the uplink budget, including refuge chambers, crib rooms, shaft stations and workshops.
- Every item on the feeder audit list working on its replacement path.
- Recorder captures every group and private call and can be searched by time and radio.

## 8. What would change this design

- The surface network is large or third-party owned: two networks stay (section 3).
- DAMM cannot show the bridge carrying an emergency call in a witnessed test: the transition needs wider dual-fitting instead.
- The cable fails its 400 MHz sweep: budget for new feeder, or fibre remotes with antennas in the main travelways.
- No DAMM underground reference site can be produced: add a paid pilot on one level before committing the whole mine.
