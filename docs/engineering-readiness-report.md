# Event Volunteer Hub — Engineering Readiness and Handoff Report

**Report date:** December 13, 2026  
**Prepared by:** Fall 2026 cohort  
**Application repository:** [Event Volunteer Hub](https://github.com/Community-TOS-Projects/event-volunteer-hub)  
**Project requirements:** [Proposal v2.0](https://github.com/Community-TOS-Projects/event-volunteer-hub/blob/main/docs/EventVolunteerManagement_Proposal_v2.0.pdf)  

> **Report purpose:** Give the client an accurate picture of what Event Volunteer Hub (EVM) can do now, and give future contributors a practical starting point for continued development. This is a work-in-progress report, not a claim that the application is complete.
>
> **Instructions for contributors:** Replace bracketed placeholders and the guidance notes below with concise, evidence-based information. Collaborate on **one** report. Link to existing issues, PRs, EDL entries, and setup instructions rather than duplicating them. Distinguish **merged and verified** work from **open PRs**, **backend-only foundations**, and **planned functionality**. Remove these instructions before the report is finalized.

## 1. Project Overview

The Event Volunteer Hub (EVM) is an open-source, responsive web application intended to centralize nonprofit event creation, volunteer registration, shift scheduling, task assignment, and attendance tracking. Designed to support nonprofit organizations, event coordinators, and community volunteers, EVM aims to streamline event logistics by giving coordinators tools to organize events and assign roles while providing volunteers with a clear interface to browse opportunities, register for shifts, and track participation. While several of these capabilities are not yet implemented as complete end-to-end user workflows, they represent the core target functionality guiding the platform's design.

Development during the Fall 2026 semester has been guided by the approved [Proposal v2.0](https://github.com/Community-TOS-Projects/event-volunteer-hub/blob/main/docs/EventVolunteerManagement_Proposal_v2.0.pdf), which defines the core functional requirements and target user workflows for the platform. Rather than a finished production delivery, EVM is currently an active, evolving adaptation of the inherited MeetHub application. This report documents the verified capabilities merged into the `main` branch as of December 2026, distinguishes completed work from open pull requests and backend-only foundations, and outlines the remaining limitations and priorities for future contributors.

## 2. Current Functionality

<!-- Describe what a person can actually accomplish in the current verified application.
Use the five functional areas reviewed earlier in the semester. Add rows for distinct workflows when a single area contains both working and unfinished features.

Suggested status labels:
- Implemented: usable end-to-end and verified on the version reviewed.
- Partially Implemented: some working behavior, but important steps are missing.
- Missing: required behavior does not exist.
- Deficient: behavior exists but does not work correctly or reliably.
- Needs Verification: implementation exists but has not been confirmed on the version reviewed.

Do not call a feature implemented solely because a database model, template, or open PR exists.
Include a link to relevant evidence where possible (merged PR, test, screenshot, issue, or file).
-->

| Functional area | Verified capabilities / user workflow | Status | Gaps or qualifications | Evidence |
| --- | --- | --- | --- | --- |
| Accounts, Roles, and Organizations | [What works for accounts, roles, or organizations?] | [Status] | [Limitations] | [Link] |
| Event Management and Discovery | [What works for creating, managing, or finding events?] | [Status] | [Limitations] | [Link] |
| Volunteer Registration and Scheduling | [What works for joining, signing up, or scheduling?] | [Status] | [Limitations] | [Link] |
| Attendance and Reporting | [What works for recording participation or producing reports?] | [Status] | [Limitations] | [Link] |
| Communications and User Experience | [What works for notifications, comments, navigation, accessibility, etc.?] | [Status] | [Limitations] | [Link] |

**Overall assessment:** [In 2–4 sentences, summarize what is demonstrably usable now and the most important functionality still missing.]

## 3. Engineering Progress

Work this semester focused on making the inherited application reliable and usable for volunteer events, and on defining requirements so future features are built correctly. All items below are merged into `main` unless marked otherwise.

| Improvement | Why it matters | Integration status / evidence |
| --- | --- | --- |
| Fixed event attendance and added regression tests | Signing up to attend an event works reliably, and tests catch it if it breaks again. | Merged: [#6](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/6), [#18](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/18) |
| Event categories, date field, and volunteer capacity | Coordinators can organize events and set how many volunteers they need, a first step toward the proposal's capacity limits. | Merged: [#20](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/20), [#19](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/19), [#67](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/67) |
| Password reset | Users who forget their password can recover their account. Production email delivery is not yet configured. | Merged: [#57](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/57) |
| Event browsing and sharing | Volunteers can scan events in a list view and share events with others. | Merged: [#53](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/53), [#59](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/59) |
| Account navigation fixes | Users can log out and move between the login and sign-up pages. | Merged: [#16](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/16), [#24](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/24) |
| Event edit and delete restricted to the event's creator | Before this, any signed-in user could edit or delete any event by going to its URL. Now only the creator can, which protects event data from accidental or malicious changes. | Merged: [#38](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/38) |
| Event delete page fixed | The delete page crashed because its template was never closed, and it showed misleading notification text. It now loads and works correctly, and a test confirms that deleting an event actually removes it. | Merged: [#58](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/58) |
| Requirements for roles, shifts, and volunteer sign-up | Future teams have agreed definitions to build from instead of guessing. | Merged (documentation): [#25](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/25), [#27](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/27), [#39](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/39) |
| Relational database models | Foundation for future volunteer features. | Merged: [#29](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/29). Backend only; no user workflow yet. |

**Not yet integrated:**
- [PR #75](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/75): replaces the remaining "MeetHub" branding with "Event Volunteer Hub" ([#74](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/74)). Open; some changes are still needed before it is ready to merge.
- [PR #73](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/73): adds event search plus category, date, and venue filters. Open; awaiting review.
- PRs [#60](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/60), [#61](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/61), [#62](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/62), and [#69](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/69) are behind `main` and need conflict resolution or closing before they can be integrated.

## 4. Known Issues and Limitations

<!-- Summarize the *highest-impact* remaining gaps rather than reproducing the entire GitHub backlog.
Prioritize issues by their impact on real users, security/correctness, integration, and project goals.
Link to the GitHub issue for the full reproduction steps and acceptance criteria.
Include limitations revealed by demonstrations or tests even if an issue is not yet assigned; create/link an issue when appropriate.
Avoid declaring that every open issue has equal priority.
-->

| Priority | Issue or limitation | Impact on users or project readiness | Tracking link |
| --- | --- | --- | --- |
| [Medium] | [Add a chaperone confirmation workflow for volunteers under 18] | [This matters because it helps ensure volunteers under 18 have an appropriate chaperone arrangement, gives the organization a record that confirmation is complete, and limits sensitive details to people who need them] | [https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/68] |
| [High / Medium / Low] | [Limitation] | [Why it matters] | [Issue link] |
| [High / Medium / Low] | [Limitation] | [Why it matters] | [Issue link] |

**Important scope distinction:** [Clarify features that have backend foundations but no complete user workflow, if applicable.]

## 5. Technical Readiness

<!-- Write this section for students who will take over the repository next semester.
Do not paste the entire README; link to existing setup and usage instructions, and identify anything missing or inaccurate.
Record actual verification evidence, not assumptions or test claims copied from old PR descriptions.
Never include passwords, API keys, or secrets.
-->

### Setup and configuration

- **Setup instructions:** [Link to the README or setup documentation]
- **Prerequisites:** [Tools, runtime, database, and versions actually verified]
- **Environment configuration:** [Required/optional services or variables; describe values without including credentials]
- **Known setup or deployment limitations:** [Examples: unavailable services, local-only behavior, missing deployment configuration]

### Verification and testing

**Version tested:** [Commit SHA, branch, and date]  
**Environment:** [Operating system / relevant configuration, if known]

| Check performed | Command or method | Observed result | Notes or follow-up |
| --- | --- | --- | --- |
| [Application startup] | [Command] | [Pass / Fail / Not run] | [Details] |
| [Automated tests] | [Exact command] | [Counts and failures, or Not run] | [Link to issue/PR if needed] |
| [Critical user workflow] | [Manual steps or test reference] | [Pass / Fail / Not run] | [Details] |

### Integration and handoff condition

- **Latest verified working version:** [Commit SHA or branch]
- **Open PRs needing action:** [Links, what remains, and any conflicts/dependencies]
- **Known blockers for the next team:** [A few actionable items, or “None identified”]
- **Engineering Decision Log:** [Link to EDL repository; note pending decisions/entries requiring completion]

## 6. Recommended Next Steps

<!-- Recommend approximately 3–5 development priorities in a useful order.
For each, explain the value, prerequisite work, and whether client clarification is needed.
Base recommendations on the gap analysis and current technical state—not simply on issue numbers.
Be clear about the distinction between “recommended by the team” and “approved by the client.”
-->

| Order | Recommended work | Rationale / expected benefit | Prerequisites or dependencies | Related issue(s) |
| --- | --- | --- | --- | --- |
| 1 | [Priority] | [Why first?] | [What must happen beforehand?] | [Link] |
| 2 | [Priority] | [Why next?] | [Dependency] | [Link] |
| 3 | [Priority] | [Expected benefit] | [Dependency] | [Link] |
| 4 | [Optional] | [Expected benefit] | [Dependency] | [Link] |
| 5 | [Optional] | [Expected benefit] | [Dependency] | [Link] |

**Recommended starting point for the next team:** [One short paragraph identifying the first practical steps.]

## 7. Questions for the Client

<!-- List a few specific decisions or requirements the development team should not guess about.
Each question should provide enough context for a useful answer. Where helpful, give the alternatives and their implications.
Examples of themes: role permissions; direct versus approval-based sign-up; volunteer availability and shift assignment; cancellation/notification expectations; reporting priorities.
Do not ask questions already answered by Proposal v2.0 or the existing documentation.
Record client responses after the presentation and link follow-up issues/EDLs as appropriate.
-->

| Question / decision needed | Why the answer matters | Related requirement or issue | Client response / follow-up |
| --- | --- | --- | --- |
| Should the application support multi-day events, including events that cross midnight or span multiple dates? | Proposal v2.0 is unclear on whether events may run beyond one calendar day. The answer determines whether event dates and times need to be replaced with start and end timestamps, whether shifts may have different dates, and how assignments and attendance should be calculated across dates. Continuing with the current same-day model would reject overnight or multi-date events; adding true multi-date support would require major data-model, validation, scheduling, and migration changes. | Event Time Structure and Shift Requirements, open question 4: “Multi-date Event Shifts”| [To be recorded] |
| When a volunteer signs up, should they be confirmed immediately or wait for Coordinator approval? If approval is required, should every organization use the same rule, or should each organization, event, or shift decide whether approval is required? Also, should a pending approval request reserve a spot? | This determines whether volunteers need approval, where that approval rule is set, and how event and shift capacity is calculated while requests are pending. | [Issue #68 - Add a chaperone confirmation workflow for volunteers under 18](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/68), [Issue #54 - Add volunteer shifts](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/54) | [To be recorded] |
| Can a person have a different role in different organizations? For example, could they be a Coordinator for Organization A and a Volunteer for Organization B? | The answer determines whether roles belong to the whole account or to each organization membership. It is important because the app must check the user's role for the organization they are currently using. | [Issue #70 - Role-Based Account Structure](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/70), [Issue #72 - Organization Membership and Ownership Structure](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/72) | [To be recorded] |
| [Specific question 3] | [What implementation choice depends on the answer?] | [Link] | [To be recorded] |

**Post-presentation follow-up:** [Summarize decisions made, owners of any actions, and links to new or updated GitHub issues/EDLs. Complete after Friday.]
