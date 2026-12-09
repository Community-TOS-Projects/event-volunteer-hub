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

| Improvement | Why it matters | Integration status / evidence |
| --- | --- | --- |
| **Restored Event Deletion Confirmation Page (`Issue #50`)** | Closed the unclosed `<style>` tag and missing `{% endblock %}` in `meethub/events/templates/events/delete.html`, resolving a `TemplateSyntaxError` 500 crash and restoring proper JavaScript/layout rendering on the confirmation screen. | Merged (`PR #[link]`); verified via `meethub/events/tests/test_delete_page.py` and browser navigation checks from event detail, edit, and profile pages. |
| **Added Model-Accurate Automated View & Login Tests** | Established focused tests using the custom `accounts.Account` model (bypassing legacy `auth.User` setup errors across older test modules) to verify authenticated route access and confirmation rendering. | Merged (`PR #[link]`); verified via `test_delete_page.py` and login-link test runs against recorded baseline test counts. |
| **Documented Week 14 Security, Privacy, and Lifecycle Gaps** | Audited `Accounts, Roles, and Organizations` and `Event Management and Discovery` against Proposal v2.0, identifying 7 concrete security, privacy, and data-integrity gaps for handoff. | Completed in `docs/engineering-readiness-report.md` (`PR #[link]`); tracked in [Issue #28](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/28), [Issue #35](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/35), and newly opened Week 14 issues. |

**Not yet integrated:** [List any open PRs your partnership still has awaiting review, e.g., `PR #[link]` (blocked on review/merge), or delete this line if all your PRs are merged.]
## 4. Known Issues and Limitations

| Priority | Issue or limitation | Impact on users or project readiness | Tracking link |
| --- | --- | --- | --- |
| High | **Stored XSS in Event Descriptions** (`\|safe` rendering of unsanitized TinyMCE HTML in `detail.html` and `list_of_events.html`) | Any authenticated user can inject scripts into event descriptions that execute in coordinators' and volunteers' browsers, bypassing role protections and compromising session security. | [Link new GitHub issue] |
| High | **Missing Organizational Isolation & Server-Side RBAC** | All nonprofits share a single global workspace, exposing volunteer data across organizations, and any authenticated user can modify or delete any event without ownership or role checks. | [Issue #28](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/28), [Issue #35](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/35) |
| High | **Exposure of User PII (Emails & Minor DOBs)** (`profile_detail.html` lines 27 & 32) | Any logged-in user can enumerate sequential profile URLs to view other users' email addresses and full dates of birth, creating privacy risks for under-18 volunteers. | [Link new GitHub issue] |
| Medium | **No Date Validation for Past Events & Signups** (`EventList`, `attend_event`, `EventForm`) | Past events clutter the default event directory, volunteers can register for events that already occurred, and coordinators can create events with past dates. | [Link new GitHub issue] |
| Medium | **Case-Sensitive Duplicate Email Registration** | `normalize_email` only lowercases the domain, allowing users to register multiple accounts with the same email by varying letter casing and fragmenting volunteer records. | [Link new GitHub issue] |
| Medium | **Missing Automated Email Notifications** | Volunteers receive no automated confirmations, reminders, schedule updates, or cancellation alerts, increasing the risk of missed shifts and unreliable event coverage. | [Link new GitHub issue] |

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

1. **Under-18 Volunteer Privacy:** Should full dates of birth and email addresses on user profiles be restricted strictly to administrators and the account owner, or would collecting an age-eligibility confirmation (e.g., "18 or older") meet your compliance needs without storing minor birthdates?
2. **Shared Events Across Organizations:** When multiple nonprofits collaborate on a joint event, what volunteer details (e.g., name only vs. email and phone number) should coordinators from a partner organization be allowed to view?
3. **Past Events & Historical Records:** Should past events remain visible to volunteers under a separate "Past Events" archive filter for tracking volunteer hours, or should they be hidden from general volunteer browsing after the event date passes?
4. **Notification Priorities:** Among registration confirmations, shift reminders, schedule updates, and event cancellations, which automated email notifications are highest priority for your initial launch?

**Post-presentation follow-up:** [Summarize decisions made, owners of any actions, and links to new or updated GitHub issues/EDLs. Complete after Friday.]
