# 06: Analytics and consent

**Spec:** [Portfolio launch](../spec.md)

**What to build:** A visitor chooses whether to be measured. Larissa sees what visitors open most, and which application link brought them.

**Blocked by:** 02, 03, 04, 05. Also needs Larissa's Google Analytics property and Looker Studio access.

**Status:** ready-for-agent

- [ ] Accept and decline have equal weight, and the whole site works either way
- [ ] Before a choice and after a decline, no request goes to Google Analytics
- [ ] The choice is remembered and can be changed from the footer
- [ ] Changing from accept to decline stops measurement right away
- [ ] The footer links to a short privacy notice in plain English
- [ ] After consent, each event in the Spec is sent once per action, except video play, which ticket 07 adds
- [ ] Application links use opaque codes, and no personal data is sent
- [ ] The banner works by keyboard and screen reader and does not hide content on a phone
- [ ] Larissa sees real test events in the Looker Studio dashboard
- [ ] Browser tests and the writing check pass at all three sizes, with Google Analytics simulated
