# Design follow-ups

- [x] Define which CLI observation supplies the selected detail's relationships.
  `graph` supplies edges; `node --content` also supplies incoming and outgoing edges.
  Choose the source and provenance for the displayed neighborhood when these reads
  differ after an external edit. Define endpoint traversal when a newer detail read
  names an ID absent from the loaded graph. Keep separate observations explicit;
  this does not require atomic reads or automatic watching.
- [x] Define the HTTP Host and origin validation policy for the existing read API.
  Specify accepted Host values, including port handling, and how requests with an
  absent or `null` Origin are handled. Same-origin browser GET requests can omit
  Origin, so header absence alone does not distinguish them from unrelated-site
  requests. State how the service admits normal UI reads while rejecting cross-origin
  API requests, and make these cases part of the existing safety checks. This does
  not require a write-token mechanism or remote access.
