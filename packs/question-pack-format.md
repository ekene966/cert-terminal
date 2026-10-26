# Question packs for CERT//TERMINAL

Settings -> Question packs -> **Import pack**. Packs add questions to daily sessions, drills and exams, with no API key needed.
Rejected rows are listed with the reason, the rest are imported. Remove a pack at any time. Packs are saved with your progress export.

## CSV (multiple-choice only)
Header row required: `track,domain,question,a,b,c,d,correct,explanation`
- `track` is optional (e.g. `Security+`). `domain` is a domain short name (`Threats`, `Fundamentals`, `LX-Sys`...), id (`S2`) or full title.
- `correct` is `A`-`D` or `1`-`4`. Exactly four different options. An explanation is required.
- Quote fields that contain commas or line breaks (`"like, this"`).

## JSON (multiple-choice and performance questions)
```json
{"format":"cert-terminal-pack","version":1,"name":"My pack","reviewed":false,"track":"Security+","questions":[
 {"type":"mcq","domain":"Threats","question":"Which attack redirects users to a fake site by tampering with DNS?","options":["Pharming","Smishing","Vishing","Whaling"],"correctIndex":0,"explanation":"Pharming tampers with name resolution.","wrong":["","SMS phishing, not DNS.","Voice phishing, not DNS.","Targets executives."]},
 {"type":"match","domain":"Concepts","title":"CIA triad","scenario":"Match each property to a control.","items":["Confidentiality","Integrity"],"choices":["Encryption","Hashing"],"answer":[0,1],"why":"Encryption hides data; hashes detect change."},
 {"type":"order","domain":"Operations","title":"Patch rollout","items":["Test","Back up","Pilot","Deploy"],"why":"..."},
 {"type":"fw","domain":"Architecture","title":"Publish a web server","nodes":["Internet","Web server"],"ports":["80","443"],"maxRules":4,
  "packets":[{"src":"Internet","dst":"Web server","proto":"tcp","port":"443","expect":"allow"},
             {"src":"Internet","dst":"Web server","proto":"tcp","port":"80","expect":"deny"},
             {"src":"Web server","dst":"Internet","proto":"tcp","port":"443","expect":"deny","hidden":true}]}
]}
```
- `order`: list the items in the CORRECT order; the app shuffles them.
- `match`: `answer[i]` is the index in `choices` for `items[i]`; one choice may serve several items.
- `fw`: packets are tested against the learner's rules, top to bottom, first match wins, default deny. `hidden:true` hides a packet from the requirements list (it tests the default deny). The importer rejects firewall questions that cannot be solved with plain allow rules.
- Duplicates of built-in or already imported questions are skipped.

## Quality
The app cannot judge whether a pack is correct. `"reviewed": true` only records that the author says so. Report wrong questions with the report button; reported questions are hidden everywhere.
"Export my AI cache" writes the fact-checked questions your AI provider generated as a pack, which is a good starting point for human review.
