# 10 · Jira → Asana → GitHub

## Shared requirement

**Emergency appointment notification**

As a receptionist, I want a notification when an emergency appointment is
booked, so I can prioritize the patient.

**Acceptance:** Emergency booking creates a notification; a routine booking does not.

## Sample sequence

1. Create Jira story **HOSP-12** with the requirement.
2. Create Asana task **Emergency appointment notification**; link the Jira story.
3. Create GitHub issue **#8**; link the Jira story and Asana task.
4. Create branch `feature/emergency-notification`.
5. Commit: `Add emergency appointment notification`.
6. Open a PR referencing **Closes #8** and linking Jira and Asana.
7. Review and merge; update Jira and Asana to Done.

**Trace:** Jira HOSP-12 → Asana task → GitHub #8 → branch → commit → PR → main.

These are illustrative records, not live links or proof of integration.
