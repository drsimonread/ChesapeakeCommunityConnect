# Processor and international-transfer review

**Status: Draft checklist for project-lead, professor, and controller review — no provider agreement or transfer decision is approved**

This checklist is for identifying service providers, verifying contract coverage, and preparing questions for the person who controls the relevant accounts. It is not a processor agreement, transfer impact assessment, or legal sign-off. The project team should not sign terms on behalf of an institution unless explicitly authorized.

## Provider inventory to confirm

| Service / provider | Processing indicated by repository | Provider role / contract status | Location and transfer questions | Evidence / next action |
|---|---|---|---|---|
| Google Cloud App Engine and Cloud Logging | Application hosting; runtime/platform logs may include request metadata and exception details | Google is a cloud provider for configured services. Confirm the contracting entity, project owner, exact services, and whether the applicable Google Cloud Data Processing Addendum is incorporated into the institution's agreement | Confirm App Engine region, log storage/exports, support access, subprocessors, and any transfers outside the chosen region | Cloud project owner to export service/region and logging settings; institution to verify the applicable agreement and DPA |
| MariaDB database host | Production configuration connects to a MariaDB-compatible database using `MARIADB_HOST` and related environment variables | **Unknown:** MariaDB is database software; identify the company/service hosting the production database and whether it is a separate processor | Confirm provider, database region, backups/replicas, remote administration/support access, and transfer destinations | Obtain the production service name, region, contract, DPA/processor terms, and backup configuration from the database owner |
| Google Maps Platform / Geocoding / Maps JavaScript | Submitted addresses are geocoded; site browsers load Google Maps assets and make map-related requests | Confirm which Google Maps APIs and product terms apply to this project, and the roles/terms for each data flow. Do not assume a general cloud DPA covers every Maps service | Confirm API configuration, data sent per request, project/location settings, retention, and any applicable transfer safeguard | Cloud/project owner and controller to review enabled APIs, current Maps terms, privacy notices, and transfer requirements |
| Google Identity / sign-in | Google sign-in sends an ID token to CCC; CCC stores a Google subject identifier and may store email/name on the member record | Confirm applicable Google Identity terms and the role Google has for authentication, token verification, and any related processing | Confirm token-verification endpoints, service terms, metadata processing, and relevant transfer details | Review production sign-in configuration and applicable Google terms with the controller |
| Outbound email / SMTP | Password-reset email may include account email, username, and a reset link/token; production backend is environment-configured | **Unknown:** identify the live SMTP/mailbox provider, contract, and whether a DPA is available/needed | Confirm mail processing location, mailbox copies, logs, support access, subprocessors, and transfer destinations | Inspect production email environment configuration with the authorized operator; document provider and retention |
| GitHub repository and developer clones | Stores source code and project documents; production data is not intended to be committed. The local SQLite file is gitignored at the current revision | GitHub provides repository hosting. Confirm repository visibility, membership, institution agreement, and applicable terms | Check collaborator locations/access, GitHub service terms, and any personal data accidentally present in commits/issues/logs | Review repository visibility and access; inspect history for accidental data exports. Do not use GitHub as a production-data backup |
| Developer workstations / VMs | May contain local SQLite databases, media, test data, logs, or exports | **Unknown:** identify who administers each development VM/device and any backup service | Confirm device/VM locations, account access, disk encryption, backup copies, and whether real production data is ever copied | Agree synthetic/minimised-data practice and a secure deletion procedure with the project lead and professor |

## Contract and Article 28 review checklist

For each service that acts as a processor on behalf of the controller, the institution/controller should verify the actual agreement and service scope. Record the service name, agreement owner, agreement version/date, and reviewer in the table below. A public terms page alone does not establish that the institution's account is covered.

- [ ] The controller and processor legal entities are identified.
- [ ] The service and processing instructions are described and limited to the agreed purposes.
- [ ] Confidentiality commitments and appropriate technical/organisational security measures are documented.
- [ ] Subprocessor authorization, list, change notices, and objection process are understood.
- [ ] Assistance with data-subject requests, security incidents, DPIAs, and regulator enquiries is covered.
- [ ] Personal-data breach notification timing and contact path are documented.
- [ ] Audit, compliance evidence, and security assurance options are available.
- [ ] Return/deletion at end of service and deletion from backups/recovery copies are addressed.
- [ ] Locations, support access, and any international transfers are known.
- [ ] Current DPA/processor terms apply to the exact selected services and institutional account.

## Region and transfer decision record

No hosting region or transfer safeguard is selected in this draft. The cloud/project owner and responsible controller should record a decision only after reviewing the live service configuration and provider terms.

| System / data flow | Actual provider and service | Region(s), including backups/support access | Transfer destination, if any | Transfer mechanism / assessment | Decision owner and evidence |
|---|---|---|---|---|---|
| App Engine and Cloud Logging | To confirm | To confirm | To confirm | To confirm with controller/privacy contact |  |
| Production MariaDB and backups | To confirm | To confirm | To confirm | To confirm with controller/privacy contact |  |
| Google Maps and Google Identity | Google services; exact products/terms to confirm | To confirm | To confirm | To confirm with controller/privacy contact |  |
| Email provider | To confirm | To confirm | To confirm | To confirm with controller/privacy contact |  |
| GitHub and development copies | GitHub plus team-managed devices/VMs | To confirm | To confirm | To confirm with controller/privacy contact |  |

Where a transfer to a country without an applicable adequacy decision is identified, the controller/privacy contact should determine the appropriate transfer mechanism and whether a transfer impact assessment or supplementary measures are needed. Do not infer the destination or safeguard from the vendor name alone.

## Decision and sign-off record

| Decision | Owner / reviewer | Evidence or agreement reference | Date / status |
|---|---|---|---|
| Controller and institutional authority to accept provider terms identified |  |  | Pending |
| Google Cloud service terms and DPA reviewed for actual project/services |  |  | Pending |
| Google Maps and Identity terms/roles reviewed |  |  | Pending |
| MariaDB host and processor terms identified and reviewed |  |  | Pending |
| Email provider and terms identified and reviewed |  |  | Pending |
| Regions, transfers, and safeguards approved |  |  | Pending |
| Backup, log, and deletion commitments approved |  |  | Pending |

## References

- [GDPR, Regulation (EU) 2016/679, Articles 28 and 44–49](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng).
- [Google Cloud Data Processing Addendum](https://cloud.google.com/terms/data-processing-addendum) — verify applicability to the institution's agreement and exact services.
- [Google Maps Platform Terms](https://cloud.google.com/maps-platform/terms) — verify the current terms and service-specific privacy disclosures for enabled APIs.
