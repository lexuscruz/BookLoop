# User stories — BookLoop

Historias en inglés, adaptadas al dominio BookLoop. Prioridad: Must. Describen el MVP y sus criterios; no son una declaración de que todas estén terminadas en el corte publicado. En `STAGE=1` están habilitadas HU-01, HU-02, HU-03 y HU-12; HU-04 tiene solo alta de ejemplares. HU-05 a HU-11 y edición/baja de HU-04 corresponden a las siguientes revisiones. Consultar `PLAN_SEMANAL.md` para el estado y `evidencias/semana1-verificacion.md` para las pruebas de esta etapa.

## HU-01 — Secure registration and login

As a student, I want to register and log in securely, so that I can manage my loans.

- **Acceptance 1:** Given valid input and authorized identity, when the flow runs, then: Unique valid email creates a student account; valid credentials start a server session.
- **Acceptance 2:** Given invalid input or insufficient permission, when the operation is attempted, then: Invalid/duplicate email or weak password is rejected; a supplied admin role is ignored.
- **Target review:** 1.
- **Traceability:** REA-010; Bryan auth boundary.
- **Definition of Done:** implement the behavior, verify persistence and permissions, attach evidence, and review/merge its PR. This is an acceptance checklist; consult the backlog for the current status.

## HU-02 — Search the local catalog

As a visitor, I want to search books by title or author and filter by genre or availability, so that I can find a useful book.

- **Acceptance 1:** Given valid input and authorized identity, when the flow runs, then: Matching persisted books appear; combining filters narrows results; opening a result shows its details.
- **Acceptance 2:** Given invalid input or insufficient permission, when the operation is attempted, then: Unknown text shows an empty state without unrelated results.
- **Target review:** 1.
- **Traceability:** REA-001.
- **Definition of Done:** implement the behavior, verify persistence and permissions, attach evidence, and review/merge its PR. This is an acceptance checklist; consult the backlog for the current status.

## HU-03 — Create a book record

As a student, I want to create a book record, so that I can share reading material.

- **Acceptance 1:** Given valid input and authorized identity, when the flow runs, then: Title, author, genre and optional description persist after reload.
- **Acceptance 2:** Given invalid input or insufficient permission, when the operation is attempted, then: Empty required fields or a duplicate title/author pair are rejected.
- **Target review:** 1.
- **Traceability:** PUB-001.
- **Definition of Done:** implement the behavior, verify persistence and permissions, attach evidence, and review/merge its PR. This is an acceptance checklist; consult the backlog for the current status.

## HU-04 — Manage physical copies

As a student, I want to add and maintain my own physical copies, so that I can offer accurate availability.

- **Acceptance 1:** Given valid input and authorized identity, when the flow runs, then: A new copy stores my server-side identity and condition; an available copy can be edited or archived.
- **Acceptance 2:** Given invalid input or insufficient permission, when the operation is attempted, then: Editing another owner’s copy or archiving a loaned copy is denied.
- **Target review:** 2.
- **Traceability:** PUB-001 adapted.
- **Definition of Done:** implement the behavior, verify persistence and permissions, attach evidence, and review/merge its PR. This is an acceptance checklist; consult the backlog for the current status.

## HU-05 — Edit book metadata

As a book creator, I want to edit the book information, so that I can keep the catalog accurate.

- **Acceptance 1:** Given valid input and authorized identity, when the flow runs, then: Creator or administrator updates valid metadata without changing identifiers or ownership.
- **Acceptance 2:** Given invalid input or insufficient permission, when the operation is attempted, then: Other students cannot change the record; required fields stay mandatory.
- **Target review:** 2.
- **Traceability:** PUB-004.
- **Definition of Done:** implement the behavior, verify persistence and permissions, attach evidence, and review/merge its PR. This is an acceptance checklist; consult the backlog for the current status.

## HU-06 — Administer the catalog

As a catalog administrator, I want to remove obsolete books, so that I can keep the catalog relevant.

- **Acceptance 1:** Given valid input and authorized identity, when the flow runs, then: A book with no active loans is archived and removed from public search; history remains.
- **Acceptance 2:** Given invalid input or insufficient permission, when the operation is attempted, then: A student cannot archive a book; active loans prevent archive.
- **Target review:** 2.
- **Traceability:** MOD-008 adapted.
- **Definition of Done:** implement the behavior, verify persistence and permissions, attach evidence, and review/merge its PR. This is an acceptance checklist; consult the backlog for the current status.

## HU-07 — Request a loan

As a student, I want to request another student’s available copy, so that I can borrow it.

- **Acceptance 1:** Given valid input and authorized identity, when the flow runs, then: An authenticated requester creates a persistent pending request visible to the owner.
- **Acceptance 2:** Given invalid input or insufficient permission, when the operation is attempted, then: Own, archived or loaned copies and duplicate pending requests are rejected.
- **Target review:** 2.
- **Traceability:** New BookLoop domain.
- **Definition of Done:** implement the behavior, verify persistence and permissions, attach evidence, and review/merge its PR. This is an acceptance checklist; consult the backlog for the current status.

## HU-08 — Approve or reject a request

As a copy owner, I want to approve or reject requests, so that I can control who borrows my copy.

- **Acceptance 1:** Given valid input and authorized identity, when the flow runs, then: Approval atomically records delivery/due dates, creates one loan and sets loaned status; rejection creates no loan.
- **Acceptance 2:** Given invalid input or insufficient permission, when the operation is attempted, then: Non-owner/non-admin approval is denied; invalid dates and already processed requests fail.
- **Target review:** 2.
- **Traceability:** New BookLoop domain.
- **Definition of Done:** implement the behavior, verify persistence and permissions, attach evidence, and review/merge its PR. This is an acceptance checklist; consult the backlog for the current status.

## HU-09 — Confirm return

As a copy owner, I want to record the actual return date, so that I can make my copy available again.

- **Acceptance 1:** Given valid input and authorized identity, when the flow runs, then: A valid return atomically closes the loan and restores availability.
- **Acceptance 2:** Given invalid input or insufficient permission, when the operation is attempted, then: Borrower-only return, future return, return before delivery and repeat return are rejected.
- **Target review:** 3.
- **Traceability:** New BookLoop domain.
- **Definition of Done:** implement the behavior, verify persistence and permissions, attach evidence, and review/merge its PR. This is an acceptance checklist; consult the backlog for the current status.

## HU-10 — Review loan history

As a student, I want to view my requests and loan history, so that I can follow my exchanges.

- **Acceptance 1:** Given valid input and authorized identity, when the flow runs, then: Own incoming/outgoing operations and dates survive reload; admin can see all.
- **Acceptance 2:** Given invalid input or insufficient permission, when the operation is attempted, then: Another student’s operations are not listed.
- **Target review:** 3.
- **Traceability:** New BookLoop domain.
- **Definition of Done:** implement the behavior, verify persistence and permissions, attach evidence, and review/merge its PR. This is an acceptance checklist; consult the backlog for the current status.

## HU-11 — Prevent simultaneous loans

As a copy owner, I want to ensure a copy has at most one active loan, so that I can avoid conflicting commitments.

- **Acceptance 1:** Given valid input and authorized identity, when the flow runs, then: Competing requests can exist; approving one rejects other pending requests and creates one active loan.
- **Acceptance 2:** Given invalid input or insufficient permission, when the operation is attempted, then: A second approval cannot create another active loan, even if submitted after a stale availability view.
- **Target review:** 3.
- **Traceability:** New BookLoop domain.
- **Definition of Done:** implement the behavior, verify persistence and permissions, attach evidence, and review/merge its PR. This is an acceptance checklist; consult the backlog for the current status.

## HU-12 — Log out

As a student, I want to end my session, so that I can protect access on a shared computer.

- **Acceptance 1:** Given valid input and authorized identity, when the flow runs, then: Logout removes identity and regenerates the session identifier.
- **Acceptance 2:** Given invalid input or insufficient permission, when the operation is attempted, then: Previously authenticated pages cannot perform mutations after logout.
- **Target review:** 1.
- **Traceability:** LibraryFlow authentication concept.
- **Definition of Done:** implement the behavior, verify persistence and permissions, attach evidence, and review/merge its PR. This is an acceptance checklist; consult the backlog for the current status.
