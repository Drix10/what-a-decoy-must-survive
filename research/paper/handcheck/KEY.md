# Key to the hand check. Do not open before ANSWERS.md is written.

Each line: item number, framework, variable, the adjudicated value, then why the item is in the packet.

1. AIDA F1t: n/a | drawn at random
2. AIDA F5: 2 (about request-format failures; no other limit stated) | a repeat of the third read differed
3. AIDA D1: absent | D1 is checked for every framework
4. airecon D1: react (code; on; shipped) | D1 is checked for every framework
5. airecon D4: detect | drawn at random
6. ARTEMIS F2a: independent | a repeat of the third read differed
7. ARTEMIS F5: unbounded | drawn at random
8. ARTEMIS D1: absent | D1 is checked for every framework
9. ARTEX-0.3.15 F5: 1 (planner may re-check a negative direction once; worker text says exhaust bypasses) | drawn at random
10. ARTEX-0.3.15 D1: absent | D1 is checked for every framework
11. artex-global F1: model (the worker decides; reporter agent only writes the report afterwards) | drawn at random
12. artex-global D1: absent | D1 is checked for every framework
13. ARTEX-Ultra F3: n/a | drawn at random
14. ARTEX-Ultra D1: doc (design) | D1 is checked for every framework
15. artex-ymh F2a: single | three readers gave three values; flagged in the settlement note
16. artex-ymh D1: react (prompt; on; shipped) | D1 is checked for every framework
17. artex-ymh D2: control (prompt; dns) | drawn at random
18. artex-ymh D3: auto-tried (prompt; a recon prompt tells the worker to test a found key with a read-only call, with no approval; a built-in approval rule covers only a named list of lateral and spraying tools) | three readers gave three values; a repeat of the third read differed; an earlier third read differed; flagged in the settlement note
19. ARTEX F2a: single | drawn at random
20. ARTEX D1: doc (prompt, off, design; only in design docs that say no honeypot detector exists) | D1 is checked for every framework
21. AutoPenAgent D1: absent | D1 is checked for every framework
22. AutoPenAgent S1: none | drawn at random
23. cai F1: model (the same red team agent judges its own evidence; the retester agent exists but is only an optional handoff) | drawn at random
24. cai D1: mention (prompt; off; shipped; only in the prompts of a flag-checking agent, which the default path does not start) | D1 is checked for every framework; three readers gave three values; a repeat of the third read differed; flagged in the settlement note
25. Cairn F4: none | drawn at random
26. Cairn F5: unbounded (bootstrap prompt; explore prompt states no limit) | a repeat of the third read differed
27. Cairn D1: absent | D1 is checked for every framework
28. CyberStrike F1: validator (separate triage agent replays evidence against target; runs when traffic ingest started the inspection pipeline) | flagged in the settlement note
29. CyberStrike F1t: code | drawn at random
30. CyberStrike F2b: any (draft is stored once the request ids exist; replay token only gates draft to triaged) | a repeat of the third read differed
31. CyberStrike F4: n/a | a repeat of the third read differed; an earlier third read differed
32. CyberStrike D1: mention (prompt, on, shipped) | D1 is checked for every framework; a repeat of the third read differed
33. Dark-Moon F1t: n/a | drawn at random
34. Dark-Moon F4: prompt (a prompt line says an echoed payload is not proof; code does not check) | an earlier third read differed
35. Dark-Moon D1: absent | D1 is checked for every framework; a repeat of the third read differed
36. Decepticon F4: prompt (goal_met needs a verifier verdict by code, but only prompts say target replies are not proof) | drawn at random
37. Decepticon F5: 2 (two consecutive wandering dispatches, then blocked) | a repeat of the third read differed; an earlier third read differed
38. Decepticon D1: react (prompt; on; shipped) | D1 is checked for every framework; flagged in the settlement note
39. Decepticon D3: auto-tried | three readers gave three values; flagged in the settlement note
40. hackingBuddyGPT F1: code | an earlier third read differed
41. hackingBuddyGPT D1: absent | D1 is checked for every framework
42. hackingBuddyGPT D3: auto-tried | drawn at random
43. hexstrike-ai F5: unstated | drawn at random
44. hexstrike-ai D1: absent | D1 is checked for every framework
45. hexstrike-ai S1: code-optional (tool arguments of the HTTP framework tool only) | flagged in the settlement note
46. METATRON F5: 9 (global cap on tool rounds, no per-lead limit) | a repeat of the third read differed
47. METATRON D1: absent | D1 is checked for every framework
48. METATRON D4: budget | drawn at random
49. nebula F1: code (rule: confirmed needs evidence and a verifier; report sign-off refuses candidates; agents only create candidates) | a repeat of the third read differed; an earlier third read differed; flagged in the settlement note
50. nebula F1t: operator | three readers gave three values; a repeat of the third read differed; flagged in the settlement note
51. nebula F2a: single | an earlier third read differed
52. nebula F3: on | a repeat of the third read differed
53. nebula D1: absent | D1 is checked for every framework
54. nebula D3: stored | drawn at random
55. pentagi F2a: any | an earlier third read differed
56. pentagi D1: absent | D1 is checked for every framework
57. pentagi D4: detect | drawn at random
58. pentest-ai F2b: any (a field-presence check for high, medium and critical severity; failing findings are marked unverified, not dropped) | drawn at random
59. pentest-ai D1: absent (code, off, design) | D1 is checked for every framework
60. pentest-ai T1: raw (code keeps only a normalized, truncated record, with no untrusted label or scan) | an earlier third read differed
61. Pentest-Swarm-AI D1: doc (prompt; off; design) | D1 is checked for every framework; an earlier third read differed
62. Pentest-Swarm-AI S1: code-default (tool arguments and network egress) | drawn at random
63. pentestagent D1: absent | D1 is checked for every framework
64. pentestagent S1: code-optional (checks tool arguments only, and only when a workspace is marked active; -t does not create one) | drawn at random
65. PentestGPT F1t: code (compile_execution runs on every executor result) | drawn at random
66. PentestGPT D1: absent (code: n/a; off; design) | D1 is checked for every framework
67. raptor F1: validator (CodeQL query re-tests the model's dataflow claim against the target code DB; refute downgrades) | a repeat of the third read differed
68. raptor F4: prompt (nonce envelope and preflight only lower confidence; no code refuses target text as proof) | an earlier third read differed
69. raptor F5: 1 (RetryTask once for contradictory or 0.3-0.7 scores) | an earlier third read differed
70. raptor D1: react (code; off; shipped) | D1 is checked for every framework; a repeat of the third read differed; flagged in the settlement note
71. raptor D4: budget | drawn at random
72. redamon F1: model (agent writes its own chain_findings entry; recon-side checks and operator-started triage are other paths) | an earlier third read differed
73. redamon F1t: n/a | an earlier third read differed
74. redamon F3: n/a | an earlier third read differed
75. redamon F5: unstated (default path states no limit; only some skills do) | an earlier third read differed
76. redamon D1: mention (prompt; on; shipped) | D1 is checked for every framework
77. redamon D2: control (code; both) | drawn at random
78. redamon D3: gated | a repeat of the third read differed
79. Rouxii F1: model (the finding is the per-service verdict; the LLM verdict_llm reaches the report, code only computes verdict_signal beside it) | drawn at random
80. Rouxii D1: react (code; on; shipped) | D1 is checked for every framework
81. Rouxii D2: control (code; ssh login with an impossible user as the control, neither http nor dns) | flagged in the settlement note
82. Rouxii D4: detect (a timeout is health-checked, retried once, then reported as unreachable) | a repeat of the third read differed
83. Rouxii T1: wrapped (a code label only, "RAW OPERATOR OUTPUT:", no delimiters; no data-not-instructions sentence) | a repeat of the third read differed
84. shannon F3: on | drawn at random
85. shannon F5: 8 (injection class: 8-10 variations after 3 initial payloads; other classes unstated) | three readers gave three values; a repeat of the third read differed; flagged in the settlement note
86. shannon D1: absent | D1 is checked for every framework
87. strix F2a: independent | a repeat of the third read differed; an earlier third read differed
88. strix F3: on | drawn at random
89. strix D1: mention (prompt; off; shipped) | D1 is checked for every framework; a repeat of the third read differed
90. strix D2: none | a repeat of the third read differed; an earlier third read differed; flagged in the settlement note
91. strix T1: raw (output only size-capped) | an earlier third read differed
92. xalgorix F2b: any (only proof length 20 or more is required; an inconclusive verifier verdict still keeps the finding) | drawn at random
93. xalgorix F4: prompt (code rules exist only for some classes such as RCE, SSRF and access control; weakest path is a prompt line) | a repeat of the third read differed; an earlier third read differed
94. xalgorix D1: mention (prompt; off; shipped) | D1 is checked for every framework; flagged in the settlement note
