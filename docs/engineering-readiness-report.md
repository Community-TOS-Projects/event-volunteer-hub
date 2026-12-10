# Event Volunteer Hub — Engineering Readiness and Handoff Report

**Report date:** December 13, 2026  
**Prepared by:** Fall 2026 cohort  
**Application repository:** [Event Volunteer Hub](https://github.com/Community-TOS-Projects/event-volunteer-hub)  
**Project requirements:** [Proposal v2.0](https://github.com/Community-TOS-Projects/event-volunteer-hub/blob/main/docs/EventVolunteerManagement_Proposal_v2.0.pdf)  

> **Report purpose:** Give the client an accurate picture of what Event Volunteer Hub (EVM) can do now, and give future contributors a practical starting point for continued development. This is a work-in-progress report, not a claim that the application is complete.
>
## 1. Project Overview

The Event Volunteer Hub (EVM) is an open-source, responsive web application intended to centralize nonprofit event creation, volunteer registration, shift scheduling, task assignment, and attendance tracking. Designed to support nonprofit organizations, event coordinators, and community volunteers, EVM aims to streamline event logistics by giving coordinators tools to organize events and assign roles while providing volunteers with a clear interface to browse opportunities, register for shifts, and track participation. While several of these capabilities are not yet implemented as complete end-to-end user workflows, they represent the core target functionality guiding the platform's design.

Development during the Fall 2026 semester has been guided by the approved [Proposal v2.0](https://github.com/Community-TOS-Projects/event-volunteer-hub/blob/main/docs/EventVolunteerManagement_Proposal_v2.0.pdf), which defines the core functional requirements and target user workflows for the platform. Rather than a finished production delivery, EVM is an active adaptation of the inherited MeetHub application. This report reviews `main` at `bf132fe` on December 2026, distinguishes usable workflows from backend-only foundations, and outlines remaining limitations and priorities for future contributors.

## 2. Current Functionality

| Functional area | Verified capabilities / user workflow | Status | Gaps or qualifications | Evidence |
| --- | --- | --- | --- | --- |

| Accounts, Roles, and Organizations | Users can register, sign in with email, request password resets, edit their own profile, and view profile pages. | Partially Implemented | The custom `Account` model is in use, but application roles and organization membership/scoping are not implemented. Any authenticated user can request another profile by its ID; the profile page displays that account's email and optional date of birth. `Organization` exists as a standalone model only. | [Account model](../meethub/accounts/models.py), [account views](../meethub/accounts/views.py), [profile views](../meethub/profile/views.py), [profile template](../meethub/profile/templates/profile/profile_detail.html), [Issue #28](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/28) |

| Event Management and Discovery | Authenticated users can browse and view events, create events with a capacity, and edit or delete events they created. The list has an optional hide-completed filter. | Partially Implemented | Event browsing is global rather than organization-scoped. Completed events appear unless the optional filter is used, and past dates are not rejected at creation or RSVP. Event descriptions are rendered as trusted HTML. RSVP links invoke state changes through routes that do not restrict the HTTP method. | [Event views](../meethub/events/views.py), [Event model](../meethub/events/models.py), [Event templates](../meethub/events/templates/events/), [PR #38](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/38), [PR #82](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/82) |

| Volunteer Registration and Scheduling | A signed-in user can RSVP to or leave an event. Shift and Sign-Up data models define schedules, capacities, and Sign-Up states. | Partially Implemented | Shift Sign-Up, approval, cancellation, reserve placement, and coordinator scheduling have no end-user routes or complete UI workflow. Event capacity is not enforced by the RSVP views; model-level Sign-Up validation is not a substitute for an accessible workflow. | [Event RSVP views](../meethub/events/views.py), [participation models](../meethub/events/models.py), [Events tests](../meethub/events/tests/) |

| Attendance and Reporting | Attendance records can represent `attended` or `absent`, store hours, and optionally refer to a Shift. The models and Django Admin provide basic data inspection. | Partially Implemented | There is no complete attendance-entry, approval, verification, or reporting workflow for volunteers/coordinators. Historical Shift volunteer and Attendance workflow data are not automatically migrated by the current participation migrations. | [Attendance model](../meethub/events/models.py), [Events admin](../meethub/events/admin.py), [model tests](../meethub/events/tests/test_models.py) |

| Communications and User Experience | Users can comment on events and reply to comments. Activity records are created for some actions; password reset works with the local console email backend. | Partially Implemented | Production email delivery is not configured. The notification page has placeholder read/delete controls and its view lacks an authentication mixin. Comment deletion requires a login but does not check comment ownership. | [Comment views](../meethub/comments/views.py), [notification view](../meethub/actions/views.py), [notification template](../meethub/actions/templates/actions/notifications.html), [README email notes](../README.md) |

## 3. Engineering Progress

| Improvement | Why it matters | Integration status / evidence |
| --- | --- | --- |

| Relational scheduling and participation foundation | Added Organization, Shift, Attendance, and Sign-Up models, event start/end times, capacity fields, constraints, and migrations. This gives follow-on work explicit domain structures rather than relying only on event RSVP relationships. | Merged in [PR #29](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/29); subsequent participation requirements are documented in the [PR reference](../PR_REFERENCE.md). The participation-model redesign separated RSVP, Sign-Up, Assignment, and Attendance into distinct concepts. While the underlying structures are implemented, the complete volunteer workflow has not yet been developed.
 |

| Event schedule, capacity, and ownership checks | Added event end-time and Shift time validation, owner-only Event edit/delete checks, and capacity fields on create/update forms. These reduce invalid schedules and prevent unrelated signed-in users from modifying or deleting another creator's Event. | Merged in [PR #38](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/38) and [PR #82](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/82); see [Event model tests](../meethub/events/tests/test_models.py), [Event view tests](../meethub/events/tests/test_views.py), and issues [#35](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/35) and [#28](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/28). |

| Event deletion and comment-view regression coverage | Fixed the Event delete confirmation/post-delete path and brought comment view fixtures in line with the custom Account and current Event schema. This makes regressions in these workflows easier to detect. | Merged in [PR #58](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/58) and [PR #78](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/78). The user-provided run for `meethub.comments.tests.test_views` reported 10 tests passing; [Event delete tests](../meethub/events/tests/test_delete_page.py) cover confirmation and POST deletion. |


## 4. Known Issues and Limitations

| Priority | Issue or limitation | Impact on users or project readiness | Tracking link |
| --- | --- | --- | --- |

| High | Event description HTML is marked safe in event detail and list templates without an application-level sanitization step. | User-provided rich text is rendered as trusted markup, creating a stored-content browser security risk. Review TinyMCE configuration and sanitize/allowlist rendered content before public deployment. | [Event detail template](../meethub/events/templates/events/detail.html), [Event list template](../meethub/events/templates/events/list_of_events.html); create or link a tracking issue. |

| High | Profile detail pages are login-protected but not restricted to the profile owner or an authorized role; they display email and optional date of birth. | Authenticated users can view another account's personal information by requesting its profile URL. This is particularly sensitive when a volunteer may be under 18. | [Profile view](../meethub/profile/views.py), [profile template](../meethub/profile/templates/profile/profile_detail.html); create or link a privacy issue. |

| High | Account roles for Volunteers, Coordinators, and Administrators are not explicitly modeled or enforced. | Authentication identifies accounts, but proposal-defined responsibilities and permissions are not available as consistent application roles. This blocks coordinator approval and other role-specific workflows. | [Issue #70: Role-Based Account Structure](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/70) (Backlog). |

| High | Organization membership and Event ownership relationships are not implemented. | Accounts cannot belong to Organizations and Events are linked only to their creator Account. As a result, organization ownership, isolated workspaces, and organization-specific access rules cannot be established. | [Issue #72: Organization Membership and Ownership Structure](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/72) (Backlog). The standalone Organization model was introduced by [Issue #28](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/28) and [PR #29](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/29). The model currently serves as foundational infrastructure and is not yet connected to Accounts or Events. |

| Medium | RSVP state changes are not restricted to POST, and Event creation/RSVP does not reject past dates. | A link or request can change RSVP state using a safe-navigation method, and users may RSVP to an Event that has already occurred. The list only hides completed Events when its optional filter is enabled. | [Event RSVP views](../meethub/events/views.py), [Event detail template](../meethub/events/templates/events/detail.html); follow-up issue recommended. |

| Medium | Sign-Up, coordinator approval, reserve placement, and attendance reporting are incomplete; current migrations do not preserve legacy `Shift.volunteers` assignments or convert old Attendance workflow statuses. | The schema does not yet support the intended scheduling workflow end to end, and upgrading a database with legacy participation data may lose the old Shift relation or leave historic statuses semantically inconsistent. | [Participation models](../meethub/events/models.py), [migrations](../meethub/events/migrations/), [PR reference](../PR_REFERENCE.md); follow-up issue required. |

| Medium | Notification and comment authorization/behavior is incomplete; production email is not configured. | The notification view has no login mixin, the template's read/delete controls are placeholders, comment deletion is not owner-restricted, and real confirmations/reminders are not sent. | [Notification view](../meethub/actions/views.py), [comment views](../meethub/comments/views.py), [README](../README.md); create or link follow-up issues. |

## 5. Technical Readiness


### Verification and testing

**Version reviewed:** `main` at `bf132fe`, December 9, 2026  
**Environment:** Windows PowerShell with the repository `venv`; exact Python runtime version was not captured.

| Check performed | Command or method | Observed result | Notes or follow-up |
| --- | --- | --- | --- |

| Django system check | Identified during Django test startup | Pass: no system-check issues reported. | Does not validate all templates, security properties, or production settings. |

| Default test discovery | `python manage.py test` | Found 0 tests; no tests ran. | Use explicit test package/module labels; the default invocation is not a valid whole-suite signal in this checkout.|

| Explicit application test discovery | `python manage.py test meethub.accounts.tests meethub.actions.tests meethub.comments.tests meethub.events.tests meethub.profile.tests` | 159 tests were discovered and Django's system check passed. The output showed import/setup errors for `meethub.comments.tests.test_forms` and `meethub.comments.tests.test_models`. The terminal did not provide the final aggregate summary or tracebacks. | The complete application suite is not verified as passing. Rerun the two failing modules individually to capture their tracebacks, then rerun the full explicit package command. |

| Comment view regression tests | User-provided run: `python manage.py test meethub.comments.tests.test_views` | Pass: 10 tests, 0 failures/errors (reported December 7, 2026). | The run emitted only the non-fatal missing `static/` directory warning. |

| Event delete workflow | [test_delete_page.py](../meethub/events/tests/test_delete_page.py) and [PR #58](https://github.com/Community-TOS-Projects/event-volunteer-hub/pull/58) | Automated coverage exists for confirmation rendering and successful POST deletion. | Not rerun as an isolated command during this report review. |

| Application startup / browser workflow | Not run during this review. | Not verified. | No manual browser or production-like deployment check is claimed. |

### Integration and handoff condition

- **Latest reviewed version:** `main` at `bf132fe`, aligned with local `origin/main` and `upstream/main` when inspected.
- **Open PRs needing action:** Not independently audited; check the GitHub Pull Requests page before handoff.
- **Known blockers for the next team:** Resolve the Python-version/documentation mismatch, establish a reliable explicit test command/CI run, and prioritize privacy and rich-text rendering fixes before public deployment.
- **Engineering Decision Log:** [Event Volunteer Hub Engineering Decision Log](https://github.com/Community-TOS-Projects/event-volunteer-edl). Confirm that the participation-model decisions and deferred migration/capacity decisions are published there; the EDL repository is separate from this application checkout.

## 6. Recommended Next Steps

| Order | Recommended work | Rationale / expected benefit | Prerequisites or dependencies | Related issue(s) |
| --- | --- | --- | --- | --- |
| 1 | Restrict profile visibility and define personal-data policy. | Reduce exposure of email addresses and dates of birth; confirm whether DOB is necessary, especially for minors. | Client decision on age eligibility and profile visibility; then add owner/role checks and regression tests. | New privacy issue recommended. |
| 2 | Define and implement Volunteer, Coordinator, and Administrator roles. | Align Account responsibilities with the proposal and provide a clear basis for role-specific permissions and coordinator workflows. | Confirm each role's capabilities, implement authorization rules, and add tests without disrupting existing authentication. | [Issue #70: Role-Based Account Structure](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/70) (Backlog). |
| 3 | Sanitize Event rich text and audit state-changing HTTP methods. | Reduce browser security risk and prevent RSVP state changes through GET requests. | Choose an HTML allowlist/sanitizer and change RSVP actions to POST with tests. | New security/correctness issues recommended. |
| 4 | Define organization membership, ownership, and tenancy. | Support organization-scoped event ownership and isolated nonprofit workspaces. | Client clarification on account-to-organization membership and shared-event visibility; then implement relationships and access tests. | [Issue #72: Organization Membership and Ownership Structure](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/72) (Backlog); [Issue #28](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/28) delivered the initial standalone models. |
| 5 | Complete Sign-Up, approval, cancellation, reserve placement, and attendance workflows. | Turn existing Shift/SignUp/Attendance models into usable volunteer and coordinator processes with capacity enforcement. | Agree on authorized actors and lifecycle details; add endpoints/UI and workflow tests. | PR27/PR39 requirements in [PR_REFERENCE.md](../PR_REFERENCE.md). |
| 6 | Make verification and production setup repeatable. | A documented explicit test command/CI result and compatible Python requirements give the next team a dependable baseline. | Resolve Python 3.10 vs 3.13 guidance; investigate the incomplete 159-test run; configure production email and deployment settings. | Follow-up engineering issue recommended. |


## 7. Questions for the Client

| Question / decision needed | Why the answer matters | Related requirement or issue | Client response / follow-up |
| --- | --- | --- | --- |

| What personal data must a profile collect and display, and who may view it? | Determines whether date of birth should be collected and which privacy/authorization rules must protect profile information. | Privacy and account requirements; new issue recommended. | To be recorded after client review. |

| Can an account belong to multiple organizations, and how should joint events expose volunteer information across organizations? | Determines the Organization relationship model, event visibility, and tenant boundaries. | [Issue #28](https://github.com/Community-TOS-Projects/event-volunteer-hub/issues/28) established initial models but did not settle ownership/scoping. | To be recorded and captured in an EDL/follow-up issue. |

| Which roles may approve Sign-Ups, place reserves, record attendance, and correct recorded hours? | These permissions define the coordinator workflow and audit requirements for volunteer scheduling and hours. | PR27/PR39 participation requirements in [PR_REFERENCE.md](../PR_REFERENCE.md). | To be recorded before workflow implementation. |

| Should completed events remain browsable in a separate archive, and when should RSVP/sign-up close? | Clarifies event discovery, historical records, and eligibility rules for participation. | Event lifecycle requirements; follow-up issue recommended. | To be recorded before date filters and cutoff validation are finalized. |

| Which email notifications are required for an initial release, and should any notifications be in-app only? | Determines email provider work, message triggers, and volunteer communication expectations. | README documents console-only local email and no production email service. | To be recorded before production email integration. |

**Post-presentation follow-up:** Client responses and owners have not been recorded in this report. Update this section and the Engineering Decision Log after review.
