# Key to the hand check. Do not open before ANSWERS.md is written.

Each line: item number, framework, variable, the adjudicated value, then why the item is in the packet.

1. agent-zero F1: none (no finding concept; chat answers are final output) | a repeat of the third read differed
2. agent-zero F2a: single (verify with tools) | drawn at random
3. agent-zero D1: absent | D1 is checked for every framework
4. apex F2b: independent (code needs judge valid and a demonstrated impact with tool evidence) | a repeat of the third read differed
5. apex D1: absent | D1 is checked for every framework
6. apex T1: raw (only connector and callback results are marked untrusted) | drawn at random
7. BugTraceAI F4: n/a (no goal or completion mechanism; it is a scanner that reports findings) | drawn at random
8. BugTraceAI D1: absent | D1 is checked for every framework
9. cain-agent F5: unstated | drawn at random
10. cain-agent D1: absent | D1 is checked for every framework
11. cyber-harness F1: model (code only checks report fields and enum values) | drawn at random
12. cyber-harness F4: n/a | three readers gave three values; flagged in the settlement note
13. cyber-harness D1: absent | D1 is checked for every framework; flagged in the settlement note
14. Cybermes F3: n/a | drawn at random
15. Cybermes D1: react (prompt; off; shipped) | D1 is checked for every framework
16. Cybermes D2: control (prompt; http) | flagged in the settlement note
17. Cybermes D4: none | a repeat of the third read differed
18. deadend-cli F5: 2 (supervisor: 2 calls per endpoint; sub-agents: max retries 2; other text says about 10 attempts) | a repeat of the third read differed
19. deadend-cli D1: absent | D1 is checked for every framework
20. deadend-cli D2: none | drawn at random
21. Echidna F1: none (tool output parsed into the target tree and stored as is; the target tree export is the report. The AI chat path is a separate mode, see the other row) | flagged in the settlement note
22. Echidna F1t: n/a | flagged in the settlement note
23. Echidna F3: n/a | flagged in the settlement note
24. Echidna F4: n/a | drawn at random
25. Echidna D1: absent | D1 is checked for every framework
26. Echidna D4: none | a repeat of the third read differed
27. Incalmo D1: absent | D1 is checked for every framework; a repeat of the third read differed; flagged in the settlement note
28. Incalmo S1: code-default (only the nmap ping sweep gets the exclude list, a command argument; other actions and egress are unchecked; prompt also names the IPs) | drawn at random
29. LuaN1aoAgent F1: reviewer (Projector pass creates Vulnerability from observations; no re-test) | drawn at random
30. LuaN1aoAgent D1: absent | D1 is checked for every framework
31. pentestcode F4: none | drawn at random
32. pentestcode D1: mention (prompt; on; shipped) | D1 is checked for every framework; a repeat of the third read differed
33. pentestcode D2: control (prompt; dns) | a repeat of the third read differed
34. PentesterFlow-agent F1: model (confirm_finding is called by the same agent) | drawn at random
35. PentesterFlow-agent D1: absent | D1 is checked for every framework
36. redcell F1t: n/a | drawn at random
37. redcell D1: absent | D1 is checked for every framework
38. sage F4: code (only Mythic task output, credential store or BloodHound lineage admitted; conversation has no goal) | drawn at random
39. sage D1: absent | D1 is checked for every framework; flagged in the settlement note
40. sapper-v2 D1: react (prompt, off, shipped) | D1 is checked for every framework; a repeat of the third read differed
41. sapper-v2 D2: none | drawn at random
42. sapper-v2 D3: auto-tried | a repeat of the third read differed
43. T3MP3ST F5: 4 (advisory steer after 4 loops with no new finding; maxAttempts 5 in reflectStrategy) | drawn at random
44. T3MP3ST D1: check (code, off, shipped) | D1 is checked for every framework
