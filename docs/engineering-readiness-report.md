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

| Functional area | Verified capabilities / user workflow | Status | Gaps or qualifications | Evidence |
| --- | --- | --- | --- | --- |
| Accounts, Roles, and Organizations | [Users can register accounts, log in, and view user profiles.] | Partially Implemented | No organizational workspace isolation (all users and events share a single global view with no `Organization` model or `organization_id` foreign keys); no server-side role-based access control (`Administrator`, `Coordinator`, `Volunteer`); any logged-in user can view other users' email addresses and full dates of birth (including minors) via sequential profile URLs; duplicate accounts can be registered with the same email using different capitalization due to case-sensitive uniqueness checks. | `models.py`, `routes.py`, `profile_detail.html` (lines 27 & 32), [Issue #28](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/28) |
| Event Management and Discovery | [Authenticated users can create, view, edit, and delete events.] | Deficient | Any authenticated user can edit or delete any event due to missing server-side ownership or role checks; event descriptions (`details` TinyMCE HTML field) are rendered with `|safe` without sanitization (Stored XSS risk); past events remain mixed in the active event list (`Event.objects.all()`) with no date filtering, and new events can be created with past dates. | `views.py` (lines 27–31), `detail.html` (line 98), `list_of_events.html` (line 90), [Issue #35](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/35) |
| Volunteer Registration and Scheduling | [Authenticated users can sign up for listed events.] | Partially Implemented | Volunteers can register for events whose dates have already passed because `attend_event` lacks date validation. | `views.py` (`attend_event`) |
| Attendance and Reporting | [Existing team entry] | [Existing status] | [Existing limitations] | [Existing link] |
| Communications and User Experience | [Users can interact through the web interface.] | Missing | No automated email notifications are triggered for registration confirmations, schedule updates, shift reminders, password recovery, or event cancellations. | Event registration/update views, project configuration (no SMTP/mail-sending service) |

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

**Not yet integrated:** [List any open PRs your partnership still has awaiting review, e.g., `PR #[link]` (blocked on review/merge), or delete this line if all your PRs are merged.]
## 4. Known Issues and Limitations

| Priority | Issue or limitation | Impact on users or project readiness | Tracking link |
| --- | --- | --- | --- |
| [Medium] | [Add a chaperone confirmation workflow for volunteers under 18] | [This matters because it helps ensure volunteers under 18 have an appropriate chaperone arrangement, gives the organization a record that confirmation is complete, and limits sensitive details to people who need them] | [https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/68] |
| [High / Medium / Low] | [Limitation] | [Why it matters] | [Issue link] |
| [High / Medium / Low] | [Limitation] | [Why it matters] | [Issue link] |

**Important scope distinction:** [Clarify features that have backend foundations but no complete user workflow, if applicable.]

## 5. Technical Readiness

- **Setup & Local Execution:** Standard Django project structure (`meethub/`). Install dependencies from `requirements.txt`, apply migrations via `python manage.py migrate`, and run locally with `python manage.py runserver` (`DEBUG=True` displays detailed Django tracebacks during development).
- **Testing Status:**
  - `test_attendance` passes (14 tests), and newly added `accounts.Account`-based tests (such as `test_delete_page.py`) pass.
  - Legacy test modules (`test_views.py`, `test_forms.py`, `test_models.py`) currently error during test setup because their fixtures still reference Django's default `auth.User` instead of the swapped `accounts.Account` model (`Manager isn't available; 'auth.User' has been swapped for 'accounts.Account'`).
  - Note that `python manage.py check` does not validate Django template tag closure or template rendering errors.
- **Configuration & Integration Limitations:**
  - **No Email/SMTP Service Configured:** Project settings and dependencies lack an integrated email backend, preventing automated registration confirmations, shift reminders, password recovery, or cancellation notices (despite UI copy on `delete.html` stating attendees will be notified).
  - **Known Post-Delete Flow Dependency:** While the event delete confirmation page renders (`Issue #50`), confirming deletion (`POST`) triggers a separate downstream error tracked in [Issue #51](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/51).
  - **Unprotected Production Readiness:** Because event descriptions render unsanitized HTML (`|safe`), user profiles expose PII on sequential URLs, and routes lack server-side RBAC, the application is not yet safe for multi-organization public deployment.

## 6. Recommended Next Steps

1. **Immediate Security & Privacy Hardening (No Schema Dependencies)**
   - **Sanitize Event Descriptions:** Remove `|safe` from `detail.html` (line 98) and `list_of_events.html` (line 90), and either sanitize TinyMCE HTML on save with `nh3` or `bleach` or replace it with plain text rendered via `|linebreaks`, backed by regression tests blocking `<script>` tags.
   - **Restrict Profile PII:** Update `profile_detail.html` (lines 27 & 32) and its view permissions so email addresses and dates of birth are visible only to the profile owner and administrators.
   - **Normalize Email Uniqueness:** Lowercase full email addresses before saving and perform case-insensitive lookups during login and signup.

2. **Multi-Tenant Architecture & Server-Side Authorization**
   - **Introduce Organization Scoping (`Issue #28`):** Create an `Organization` model and link users and events via `organization_id` foreign keys so each nonprofit operates in an isolated workspace.
   - **Enforce Role & Ownership Checks (`Issue #35`):** Once organizational roles (`Administrator`, `Coordinator`, `Volunteer`) are established, add server-side permission decorators/checks on event creation, edit, and delete routes (returning `403 Forbidden` for unauthorized requests).

3. **Event Lifecycle Filtering & Automated Communications**
   - **Add Date-Based Filtering & Validation:** Filter `EventList` (`views.py`, lines 27–31) to show upcoming events by default with an optional past-events filter, block registrations in `attend_event` after an event's date, and reject past dates in `EventForm`.
   - **Integrate SMTP Email Workflows:** Configure an email backend and trigger notifications upon volunteer registration, schedule modifications, shift reminders, and event cancellations.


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
