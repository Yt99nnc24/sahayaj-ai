# Original presenter notes

These notes accompany the archived October planning draft, not a newly verified current-build pitch. The code now uses SQLite and includes report extraction and offline assistance. Reconcile these older notes with the [archive guide](README.md) and current code before presenting.


## Slide 1

A patient submits information. A doctor reviews it. The patient receives the approved record. That is the connection we are trying to build with SAHAYAJ AI. We are Pirates of Web, four first-year Computer Science students. Our starting point is a small web prototype, but the design allows different departments to use the same case workflow. Let us show you the problem we chose and how the two portals connect.

Source: User-supplied project brief, with MySQL selected in a follow-up. Feature status reflects the brief, not an independent code review. All interface visuals are labeled concepts. No clinical outcomes are claimed.


## Slide 2

In some consultations, the doctor receives the patient’s information in pieces. Symptoms arrive through an intake form, history comes up during the conversation, and reports sit in separate files. Patients may repeat themselves, and clinicians spend time bringing the context together. We are not claiming that every clinic works this way. We chose this information handoff as our problem because it gives us a clear software task: organize one case that both sides can follow.

Source: User-supplied project brief, with MySQL selected in a follow-up. Feature status reflects the brief, not an independent code review. All interface visuals are labeled concepts. No clinical outcomes are claimed.


## Slide 3

Our primary users are patients and verified clinicians. Clinics benefit from a workflow that different departments can reuse. The patient and doctor see different screens, but those screens refer to the same case. That case links intake, status and consultation notes. Flask handles the actions, and MySQL is our chosen database. The patient submits information and later reads the finalized record. The doctor reviews authorized cases and approves the notes. AI assistance is a planned extension of this shared workflow.

Source: User-supplied project brief, with MySQL selected in a follow-up. Feature status reflects the brief, not an independent code review. All interface visuals are labeled concepts. No clinical outcomes are claimed.


## Slide 4

We begin with a common welcome page. Choosing Patient or Doctor opens the appropriate login or signup form. After authentication, the server routes the user to the matching dashboard. The role button is a navigation choice. It is not permission to access records. A real deployment needs professional verification for doctor accounts, plus authorization checks on every patient case. Our demo will use controlled synthetic accounts. Both sign-in paths lead to the same backend.

Source: User-supplied project brief, with MySQL selected in a follow-up. Feature status reflects the brief, not an independent code review. All interface visuals are labeled concepts. No clinical outcomes are claimed.


## Slide 5

The patient intake should help the doctor review the case, so it asks for symptoms together with duration, severity and relevant history. Department-specific questions can build on those common fields. This is a concept interface, not an application screenshot. The brief describes basic patient intake in the code foundation. Profile integration, department templates, uploaded reports, status tracking and consultation history still need development or verification. The aim is to give the patient a clear submission path and a visible result.

Source: User-supplied project brief, with MySQL selected in a follow-up. Feature status reflects the brief, not an independent code review. All interface visuals are labeled concepts. No clinical outcomes are claimed.


## Slide 6

The doctor workspace keeps the assigned queue close to the patient details and notes. The doctor reviews the submitted information, writes observations and finalizes the record. Draft notes should not appear as approved advice in the patient portal. The brief includes basic doctor review functionality. Assignment rules, finalization and the patient return need integration testing. Report viewing and AI drafts are planned. That approval step matters because clinical responsibility must stay with the authorized doctor.

Source: User-supplied project brief, with MySQL selected in a follow-up. Feature status reflects the brief, not an independent code review. All interface visuals are labeled concepts. No clinical outcomes are claimed.


## Slide 7

Here is the complete intended case lifecycle. The patient submits a case. Flask validates the request and stores it in MySQL. An authorized doctor opens that case, reviews the information and finalizes the consultation. When the patient reloads the portal, it requests the approved record from the same backend. We do not need separate databases for the two dashboards. The case ID keeps intake, documents and notes connected. These status transitions must pass integration testing before the live demo.

Source: User-supplied project brief, with MySQL selected in a follow-up. Feature status reflects the brief, not an independent code review. All interface visuals are labeled concepts. No clinical outcomes are claimed.


## Slide 8

The browser uses HTML, CSS and JavaScript. Both dashboards send requests to Flask, which handles authentication, access checks and case actions. MySQL stores the shared records. In the proposed schema, patient IDs link profiles to cases, and case IDs link reports to consultations. Doctor IDs record who approved a consultation. The optional report module extracts text and creates a source-linked draft for verification. Password hashing, secure uploads and record authorization need testing. A role in the interface alone is never sufficient permission.

Source: User-supplied project brief, with MySQL selected in a follow-up. Feature status reflects the brief, not an independent code review. All interface visuals are labeled concepts. No clinical outcomes are claimed.


## Slide 9

We want departments to share the case structure while choosing the questions they need. General medicine may use symptoms and history. Dermatology can add skin concerns. Ayurveda can add Agni, Koshtha and lifestyle observations. Pediatrics and orthopedics are also within the broader vision. We are not claiming those templates are complete. Our three design choices are a connected review path, adaptable intake and future source-linked documentation. A doctor should be able to check where a drafted finding came from before accepting it.

Source: User-supplied project brief, with MySQL selected in a follow-up. Feature status reflects the brief, not an independent code review. All interface visuals are labeled concepts. No clinical outcomes are claimed.


## Slide 10

The brief describes a code foundation with Flask, authentication interfaces, patient intake and basic doctor review. MySQL is our selected database. Our demo should prove one round trip with synthetic accounts: choose Patient, log in and submit a fictional case. Log out, choose Doctor, log in with an authorized account and review the same case. Finalize the notes, then return as the patient to show the approved record. We will only demonstrate steps that have passed testing. PDF processing and AI assistance remain planned.

Delivery cue: Allow about 45 seconds for the live demonstration. Replace both screenshot placeholders with genuine captures. If a step is unavailable, explain the intended path and its current status.

Source: User-supplied project brief, with MySQL selected in a follow-up. Feature status reflects the brief, not an independent code review. All interface visuals are labeled concepts. No clinical outcomes are claimed.


## Slide 11

The intended impact is clearer case status for patients and organized intake for clinicians, with reusable workflows for clinics. We have not measured time savings or clinical outcomes. Four students can develop the MVP in modules without paid AI services. Our next steps are document processing and specialty templates. To scale, we would index MySQL queries, pool connections and move uploaded files to secure external storage. Real use also needs verified access, audit logs, interoperability and clinical evaluation of AI. We would validate usability and performance before making stronger claims.

Source: User-supplied project brief, with MySQL selected in a follow-up. Feature status reflects the brief, not an independent code review. All interface visuals are labeled concepts. No clinical outcomes are claimed.


## Slide 12

For us, the first test of SAHAYAJ AI is simple. Can a patient submit a case, can an authorized doctor review it, and can the patient see the approved result? Once that connection works reliably, we can add specialty templates and reviewable AI assistance. Our principle is the same at every stage: AI organizes, doctors decide, and patients stay informed. Thank you. We are Pirates of Web, and we are ready for your questions.

Source: User-supplied project brief, with MySQL selected in a follow-up. Feature status reflects the brief, not an independent code review. All interface visuals are labeled concepts. No clinical outcomes are claimed.

Q&A preparation (not part of the timed pitch)What works today? Describe only the modules the team has tested. The supplied brief describes authentication interfaces, patient intake and doctor review. MySQL is selected. Do not imply that the full round trip or AI is complete without testing.Why call it AI? The planned module will extract report information and create drafts linked to sources. The workflow works without AI. No integrated or clinically validated model is claimed.What is the USP? The combined design connects intake, clinician approval and patient access, with shared department templates and planned source-linked drafts. Do not claim it is the only product to do this.Why MySQL? We chose one relational database to keep users, cases and consultations connected. Explain patient_id, case_id and doctor_id relationships. Avoid claiming scalability results without load tests.How do you protect records? A real deployment needs verified doctors, server-side role and ownership checks, hashed passwords, validated uploads and audit logs. State which controls exist in the tested build.How will you scale? Start with measured load tests. Index frequent queries, pool connections, separate file storage and add secure infrastructure. Retain case-level authorization as the system grows.How will you measure impact? Run a consented pilot or synthetic usability study. Measure completion of the full case flow, time to find intake information, user task errors and unauthorized-access test results. These are proposed evaluation measures, not achieved results.How does the team understand the build? Agree who explains frontend navigation, Flask request handling, MySQL relationships and demo validation. Use actual contributions, rather than inventing member responsibilities.What happens if the demo fails? Show genuine screenshots from the tested build, explain the failure and current status, and describe the intended case path. Do not pass concept mockups off as evidence.
