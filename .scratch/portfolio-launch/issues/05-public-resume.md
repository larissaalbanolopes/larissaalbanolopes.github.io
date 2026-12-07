# 05: Public Resume

**Spec:** [Portfolio launch](../spec.md)

**What to build:** A recruiter downloads a resume in English that agrees with the site.

**Blocked by:** 01

**Status:** ready-for-agent

- [x] The resume has only Public Claims and no phone number, including in the PDF's hidden details
- [x] Arco numbers are percentages only
- [x] Facts, dates and numbers in the review draft match the site
- [x] The review PDF contains selectable text for applicant tracking systems
- [x] Larissa approves the PDF before it is committed
- [x] Download resume saves the file, with a clear file name
- [x] If the file is missing, the link looks disabled, is announced as disabled and shows "Resume coming soon"
- [x] Repeated clicks restart one toast
- [ ] Browser tests pass at all three sizes

## Comments

The selectable PDF is now installed at `site/resume/Larissa-Albano-Lopes-Public-Resume.pdf`. The download link checks for the file and announces the unavailable state if it is missing. The publish request authorizes the PDF for publication. The review copy and editable source remain in this folder. Browser tests have not been run.
