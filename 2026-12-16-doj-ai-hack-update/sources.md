# UPDATE: AI hacking wave reaches the Justice Department, Dec 16, 2026 (built ~12:55 PM ET, NOT POSTED)
Beat: tech-ai. Thread: ai-cyberattacks. Reply/quote target: our Dec 14 UPDATE https://x.com/whipcampaigns/status/2132558867695382569 (LIVE, sent 2:30 PM ET Dec 14 via Buffer; itself a quote of our Dec 10 BREAKING 2131096389513838785). Not posted anywhere (no Buffer, no X).

## Primary (verified by direct fetch)
- Forbes, Thomas Brewster, "Justice Department Hit In Massive AI-Powered Cyberattack Wave", Dec 16 2026 11:54 AM ET:
  https://www.forbes.com/sites/thomasbrewster/2026/12/16/justice-department-hit-in-massive-ai-powered-cyberattack-wave/
  - Gambit Security (Israel) researchers: an attack targeted a federal crisis-communications system that sends emergency alerts to personnel. Researchers declined to name the department; a source told Forbes it was DOJ's alert system, run out of the Office of the CIO, with evidence the hackers stole data on federal law enforcement personnel.
  - Eyal Sela (Gambit): found it via hacker logs left on a server running Artex (multi-model AI attack tool). Leaked records show access to databases that appeared to contain government employee phone numbers and text communications. Severity unclear.
  - Researchers told DOJ late last week; DOJ investigating a possible breach (per source). The service (AWS GovCloud, DOJ-managed) was taken offline; Forbes verified offline as of Dec 13.
  - DOJ spokesperson: "continues to assess the impact" of the Microsoft vulnerability and "is taking immediate steps to remediate it without disrupting operations." Did not respond to questions about a potential breach.
  - SOCRadar: a second group listed the same DOJ alert system as a target (no attempt yet) and tried an immigration-judge recruitment site; "no recorded outcome"; SOCRadar has seen no successful breach of any DOJ system.
  - SOCRadar: NemesIIS used to break into 532 internet-facing IIS servers in 56 countries, incl. three U.S. federal civilian agencies and a federal IT/defense contractor. CISA has seen ransomware groups exploiting it. Microsoft (Ben Hope) has seen attackers use agentic AI like Artex "to find and target remaining vulnerable systems at scale."

## Flaw and patch
- NemesIIS = CVE-2026-142748, CVSS 9.8, pre-auth remote code execution in classic ASP.NET on .NET Framework 3.5/4.6.2-4.8.1 under IIS; one crafted request. Found by Adam Kues (Searchlight Cyber), reported to Microsoft with OpenAI Dec 2. Fixed in Microsoft's Dec 8 .NET Framework updates (restart required; rotate machine keys — patching doesn't evict existing intruders). CISA KEV Dec 9 (federal deadline Dec 12); flagged ransomware use Dec 12. Sources: Qualys https://blog.qualys.com/vulnerabilities-threat-research/2026/12/09/nemesiis-cve-2026-142748-find-and-fix-exploited-asp-net-servers-now ; SecurityWeek https://www.securityweek.com/us-government-servers-hacked-via-nemesiis-flaw-in-ai-driven-attacks/ ; NetworkTigers https://news.networktigers.com/cybersecurity-news/attackers-are-exploiting-nemesiis-a-critical-microsoft-iis-flaw-and-patching-alone-wont-lock-them-out/
- Separate exploited IIS flaw CVE-2026-105519 fixed out-of-band Dec 10 (KEV Dec 10). Not on card.

## Agency count
- Infrawatch (via SecurityWeek, Dec 14): web shells on 81 U.S. government servers in under 13 hours Dec 9-10; ~80 sites of 65 entities: 7 federal agencies, 3 U.S. courts, 10 state agencies, 45 municipal bodies; full SYSTEM control on 31.
- Politico (Dec 14) https://www.politico.com/news/2026/12/14/hackers-microsoft-nemesiis-vulnerability-01210254 : SOCRadar counts 11 federal agencies; SOCRadar can't confirm breaches at NASA/DOE/USPTO.
- Reuters (Dec 14, via CNA): NASA, DOE, Patent Office among victims. Cybernews (Dec 15) https://cybernews.com/security/ai-hackers-breach-us-government-servers-nemesiis/
- Card grid uses "~80" (Infrawatch). Grid positions illustrative.

## Official status (as of ~12:50 PM ET Dec 16)
- DOJ: statement above (assessing impact, remediating); no confirmation of breach.
- CISA: no DOJ-specific comment found; KEV listing + ransomware flag only.
- No lawmaker/official X posts on the DOJ hack found (X search 12:45 PM ET).

## Not used
- Not cited: KFF, Fortune, CNBC, WTOL, NBC. Aggregator X posts claiming "exposed federal personnel data" as fact not used.
