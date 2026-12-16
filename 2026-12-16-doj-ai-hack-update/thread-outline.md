# Thread outline — UPDATE: AI hacking wave reaches DOJ. DRAFT, NOT POSTED.
Post as quote (or reply) of our Dec 14 UPDATE: https://x.com/whipcampaigns/status/2132558867695382569

Hook (post 1, with card.png):
UPDATE: The AI hacking wave reached the Justice Department, Forbes reports. Researchers say hackers hit a DOJ emergency alert system for staff and accessed databases that appeared to hold employee phone numbers and texts. DOJ says it is assessing the impact. What gets disclosed?

2. What was hit: a crisis-communications system that sends emergency alerts to DOJ personnel, run by the department's CIO office and hosted on AWS GovCloud. Gambit Security researchers found it through logs the hackers left on a server running Artex, an AI attack tool.
3. What DOJ says: it "continues to assess the impact" of the Microsoft flaw and "is taking immediate steps to remediate it without disrupting operations." It did not answer questions about a breach. The alert server has been offline since at least Dec. 13, Forbes verified.
4. The flaw: NemesIIS (CVE-2026-142748), rated 9.8 of 10. One crafted web request can run code on an unpatched Microsoft IIS server. Microsoft fixed it Dec. 8; CISA set a Dec. 12 deadline for federal agencies.
5. The count: Infrawatch logged web shells on 81 U.S. government servers in under 13 hours, Dec. 9-10: 7 federal agencies, 3 courts, 10 state agencies, 45 local bodies. Reuters named NASA, Energy and the Patent Office. (point back to our Dec 14 post)
6. Patching isn't the end: researchers say servers hit before the fix can keep backdoors unless keys are rotated. CISA says ransomware groups now use the flaw too.
7. Not every DOJ claim checks out: SOCRadar says a second group listed the same alert system and an immigration-judge hiring site as targets, with no successful DOJ breach recorded.
8. Sources: Forbes (Dec. 16); Gambit Security; SOCRadar; Infrawatch via SecurityWeek; Reuters; Qualys/CISA KEV.
