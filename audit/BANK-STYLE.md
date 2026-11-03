# Bank style audit

Heuristic classification (tools/bank-audit.py). `*` = core cert. All questions are single-answer multiple choice (`mcq`); multi-select, ordering and fill-in do not exist yet.

| cert | questions | scenario+qualifier | scenario | exhibit | template | recall | other | scenario share | avg stem chars |
|---|---|---|---|---|---|---|---|---|---|
| aws-ccp * | 1055 | 6 | 0 | 0 | 803 | 164 | 82 | 0.6% | 71 |
| ccna * | 2114 | 4 | 1 | 59 | 1690 | 305 | 55 | 3.0% | 68 |
| cissp * | 2983 | 13 | 0 | 0 | 2734 | 195 | 41 | 0.4% | 78 |
| linux-plus * | 1729 | 2 | 0 | 4 | 1399 | 288 | 36 | 0.3% | 62 |
| security-plus * | 1888 | 64 | 53 | 19 | 1255 | 219 | 278 | 7.2% | 84 |
| a-plus-core1 | 933 | 94 | 3 | 0 | 106 | 437 | 293 | 10.4% | 86 |
| a-plus-core2 | 975 | 48 | 2 | 0 | 368 | 490 | 67 | 5.1% | 67 |
| aws-aif | 726 | 0 | 0 | 0 | 585 | 121 | 20 | 0.0% | 72 |
| aws-cloudops | 742 | 0 | 0 | 0 | 326 | 379 | 37 | 0.0% | 66 |
| aws-dva | 869 | 2 | 0 | 0 | 409 | 420 | 38 | 0.2% | 67 |
| aws-saa | 709 | 1 | 0 | 0 | 320 | 330 | 58 | 0.1% | 69 |
| az-104 | 702 | 1 | 0 | 0 | 658 | 32 | 11 | 0.1% | 71 |
| az-305 | 627 | 1 | 0 | 0 | 534 | 75 | 17 | 0.2% | 71 |
| az-900 | 604 | 6 | 0 | 0 | 246 | 252 | 100 | 1.0% | 76 |
| ccna-automation | 577 | 7 | 0 | 4 | 217 | 317 | 32 | 1.9% | 60 |
| ccna-cybersecurity | 594 | 18 | 0 | 0 | 236 | 268 | 72 | 3.0% | 67 |
| ccnp-encor | 856 | 4 | 0 | 0 | 423 | 384 | 45 | 0.5% | 59 |
| ccst-networking | 588 | 0 | 0 | 0 | 203 | 361 | 24 | 0.0% | 57 |
| cysa-plus | 711 | 20 | 0 | 0 | 319 | 309 | 63 | 2.8% | 70 |
| network-plus | 1448 | 12 | 2 | 0 | 575 | 744 | 115 | 1.0% | 63 |
| sc-300 | 656 | 0 | 0 | 0 | 636 | 15 | 5 | 0.0% | 71 |
| sc-900 | 563 | 0 | 0 | 0 | 540 | 21 | 2 | 0.0% | 74 |
| **all** | 22649 | | | | | | | 2.0% | |

## Findings
- 22,649 questions, all single-answer multiple choice. **About 2% are scenario or exhibit style**; the rest are recall. Most recall items are generated from fact tables ("In X, what is 'Y'?", "Which term is described as: ...") with stems of 60 to 80 characters.
- Security+ (7.2%) and CCNA (3.0%, mostly CLI exhibits) have the most applied items. CISSP, Linux+, AWS CCP are near zero. The six added Cisco, Azure and AWS certs are essentially all recall.
- The heuristic is conservative: it counts a stem as a scenario only with situation wording plus a qualifier or enough length. Spot checks agree with the order of magnitude, not the exact figure.

## Targets (from the exam-format research; sources are secondary, verify against vendor objectives)
| cert | scenario target | formats the real exam uses that the bank lacks |
|---|---|---|
| security-plus | 40% | performance-based simulations (separate PBQ engine exists), multi-select |
| cissp | 60% | adaptive length, "BEST/FIRST" manager-viewpoint items |
| ccna | 35% | drag-and-drop ordering, multi-select, topology question sets |
| aws-ccp | 30% | multiple-response (choose N, no partial credit) |
| linux-plus | 35% | command/output exhibits, fill-in-the-blank, multi-select |

## Rules for new items
Original wording only; never reproduce real exam content (vendor policies prohibit it). Each stem carries a situation and a qualifier (BEST, FIRST, MOST likely); each wrong option has a distinct reason (Boson-style explanation of every option); tie to an official objective id.
