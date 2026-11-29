# Data protection impact assessment (DPIA) — draft

**Status: Working draft for project-lead, professor, and controller review — not approved**

Issue #144 asks the project to carry out a DPIA because the site may publish locations linked to named people. This draft treats a DPIA as in scope, but the responsible data controller must confirm the assessment, score risks, decide safeguards, and approve any residual risk. It is not legal advice or a completed DPIA.

## 1. Assessment details

| Item | Draft |
|---|---|
| Project / processing | Chesapeake Community Connect (CCC): member accounts, map submissions, public map display, community interaction, moderation, and associated service operations. |
| Controller | **To confirm:** identify the entity deciding purposes and means. |
| Assessment owner | Project lead and professor to coordinate; controller/DPO or institutional privacy contact to review. |
| DPO / privacy contact | **To confirm with the institution.** |
| Assessment date / version | Draft opened 2026-11-29; update date and version when reviewed. |
| Consultation | **To decide:** whether and how to seek input from affected contributors, people named in submissions, moderators, or other stakeholders. |
| Decision status | No final necessity, risk rating, mitigation acceptance, or go-live approval has been made. |

## 2. Processing description

CCC accepts account requests and member profiles, map posts, guest submissions, comments, reports, and contact messages. Approved posts can be publicly displayed with location/geocoding information. The application stores account, post, comment, report, and contact records in its database; production settings configure MariaDB, while development uses local SQLite. The repository configures Google App Engine and uses Google sign-in and Google Maps services. Live providers, locations, logging, backups, and access settings still need verification.

The code indicates that guest submissions are held for review before publication, and that guest email is used for follow-up rather than shown on the public map. The map form sends submitted addresses to Google Maps for geocoding; the stored geocoding result may contain address-like details. Free-text fields and profile images may reveal additional personal information.

For the detailed field inventory, see the [data map](./data-map.md). The [lawful-basis and Article 30 draft](./lawful-basis-and-records.md) contains the related processing record and unresolved legal-basis decisions.

## 3. Necessity and proportionality questions

These are open assessment questions, not established conclusions.

| Question | Current observation | Decision / evidence needed |
|---|---|---|
| Is publication of a location necessary for each map use case? | Location/geocoding is part of map submissions. | Decide which submissions need an exact point and whether a general area or organisation address is sufficient. Exclude private residences unless there is a justified, reviewed need. |
| Is public identification necessary? | Posts have an author relationship; account pages and map details may expose profile information. | Inventory the exact fields shown publicly. Decide whether display names, full names, profile links, or anonymous posting are appropriate for each post type. |
| Can information about people other than the submitter be avoided? | Post text and locations may identify people who did not submit the post. | Add submission guidance and moderation criteria; decide how to handle named third parties and takedown/correction requests. |
| Is Google geocoding necessary and proportionate? | The application sends address input to Google Maps and stores a geocoding result. | Identify exactly what is sent and retained, confirm Google service terms and transfers, and assess a non-Google or manual-location alternative. |
| Are data fields and free-text content minimised? | Posts, comments, reports, and contact messages include free text. | Decide which fields are required; warn users not to include unnecessary sensitive or identifying details; check if moderation guidance is needed. |
| Are access and retention proportionate? | Some content is public; guest email, reports, contacts, logs, and backups are intended to have more restricted access. | Verify route-level permissions, staff/admin roster, auditability, deletion workflows, and retention schedules before relying on restricted access. |

## 4. Initial risk register

Likelihood, impact, and residual risk are intentionally **not rated**: they require facts about the population, live exposure, safeguards, and the controller's risk method. The items below are scenarios to assess, not findings that harm has occurred.

| Risk scenario | Potential harm | Initial safeguards / options to assess | Open verification and owner |
|---|---|---|---|
| A public post links a named person to an exact or sensitive location, including a private residence | Unwanted identification, contact, harassment, or physical-safety consequences | Limit public map points to appropriate public/organisation locations; avoid publishing home addresses; moderate before publication; allow correction, removal, or objection requests | Decide allowed location types, exact public fields, moderation standard, and response path. **Owner: controller / project lead** |
| A contributor publishes information about another person without their awareness or a suitable basis | Loss of control, reputational impact, unwanted exposure | Prompt submitters to avoid unnecessary third-party data; review identifying content; publish only what is needed for the service | Define third-party content rules, notice, and takedown procedure. **Owner: controller / professor** |
| Free text, profile image, comment, or report reveals sensitive or excessive personal information | Exposure of information outside the site's intended purpose | Minimise required fields; give clear user guidance; moderate content; restrict report/contact content to staff who need it | Confirm moderation procedures, staff access, and retention. **Owner: project lead / moderator lead** |
| Guest contact email or a pending submission is exposed to public visitors or unauthorised users | Unwanted contact, phishing, or identification of a guest | Keep contact email separate from public content; limit pending-submission access; test guest email visibility and role restrictions | Verify the live public templates and authorization of moderation routes. **Owner: technical lead** |
| Google Maps or sign-in services receive more information than users expect, or data is transferred outside an approved region | Unexpected third-party processing or transfer; reduced user control | Minimise address input; disclose Google processing; delay optional browser-loaded content until the required choice is obtained if applicable; review service terms and transfer safeguards | Identify exact APIs, browser requests, project region, transfer paths, and applicable terms. **Owner: cloud/project owner and controller** |
| Retention is unclear, so declined submissions, accounts, reports, logs, or backups remain longer than needed | Increased impact of a later incident or unnecessary continued processing | Set purpose-specific periods; define deletion from active systems, logs, and backup copies; document restore-copy handling | Approve a retention schedule and verify automated/manual deletion. **Owner: controller / database and host operators** |
| Staff-only records are accessible through an endpoint without effective authorization | Exposure of contact, report, member, or guest data | Enforce server-side authentication and role checks; use least privilege; review staff access and audit administrative actions | Verify each moderator/admin route in the deployed app. Some view functions do not show local access checks; inspect URL configuration and deployed controls before asserting staff-only access. **Owner: technical lead** |
| Local development or source-control copies contain real production records | Wider access, uncontrolled copies, and uncertain deletion/backup lifetime | Use synthetic or minimised test data; prohibit routine production exports to development; review repository history and device backups | Confirm data-copy practice, contributor access, and response if real data was copied or committed. **Owner: project lead / professor** |

## 5. Mitigation and action plan

| Action | Priority | Owner | Status / evidence |
|---|---|---|---|
| Confirm controller identity, DPO/privacy contact, and who can approve the assessment | Required | Professor / institution | To do |
| Approve public fields and permitted map-location types; document how third-party information is handled | Required before publication | Controller / project lead | To do |
| Verify server-side access control for pending submissions, contact messages, reports, and member administration | Required before relying on restricted access | Technical lead | To do |
| Confirm Google Maps/sign-in services, actual data flows, project location, contract terms, and transfer safeguards | Required before approval | Cloud/project owner / controller | To do |
| Identify MariaDB host, App Engine region, logs, backups, media storage, access roster, and deletion process | Required before approval | Cloud/database owner | To do |
| Set retention periods for accounts, requests, posts, comments, reports, contacts, sessions, media, logs, and backups | Required before approval | Controller / professor | To do |
| Review user-facing privacy information, submission guidance, correction/takedown route, and data-subject request handling | Required before launch/approval | Controller / project lead | To do |
| Reassess likelihood, impact, mitigations, and residual risks using the controller's approved method | Required | Controller / DPO or privacy contact | To do |

## 6. DPIA conclusion and approval

**Conclusion: pending.** No overall risk level or residual-risk acceptance is assigned in this draft. The controller must decide whether safeguards reduce risks sufficiently and whether processing can proceed. If the controller concludes that high risk remains without adequate mitigation, the controller should obtain advice from its DPO/privacy contact and determine whether prior consultation with the supervisory authority is required before proceeding.

| Review / sign-off | Name / role | Decision / comments | Date |
|---|---|---|---|
| Project lead review |  |  |  |
| Professor / capstone supervisor review |  |  |  |
| Controller approval |  |  |  |
| DPO / institutional privacy review, if applicable |  |  |  |

## References

- [GDPR, Regulation (EU) 2016/679, Articles 35–36](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng).
- [Article 29 Working Party, Guidelines on Data Protection Impact Assessment (WP248 rev.01), endorsed by the EDPB](https://ec.europa.eu/newsroom/just/document.cfm?doc_id=47711).
