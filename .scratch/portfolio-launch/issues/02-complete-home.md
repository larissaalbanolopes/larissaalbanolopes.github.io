# 02: Complete home

**Spec:** [Portfolio launch](../spec.md)

**What to build:** A recruiter scrolls the home to see highlights, About, Experience, Education, Skills, Contact and footer, and can jump between them from the navigation. Privacy and cookie links arrive with ticket 06.

**Blocked by:** 01

**Status:** ready-for-human

- [x] Sections appear in the order in the Spec, leaving the place for Case studies to ticket 03
- [x] The three highlights match the Spec
- [x] Experience runs newest first, and only its first point is sun colored
- [x] Arco roles show no absolute volumes, and every number is in the Public Claims table
- [x] About uses one column and shows no video player
- [x] Contact offers email and LinkedIn only, and the address can be selected and copied
- [x] About me, Get in touch and the navigation reach the right section, 76px below the top
- [x] The current section is marked in the navigation
- [x] The footer shows the copyright year and "São Paulo, Brazil"
- [x] Below 720px, the navigation shows only Work and About, as those sections become available
- [x] Blocks fade in and rise once, as the Spec's motion table says, and stay visible with reduced motion or JavaScript off
- [x] With JavaScript off, the whole home is visible
- [x] Headings are in order, text contrast is at least 4.5:1, and buttons are at least 44px tall
- [x] Browser tests and the writing check pass at all three sizes

## Comments

Built and passing locally, not yet published. Where the screens and the Spec disagree, the page follows the Spec: Arco volumes and figures outside the Public Claims table were left out. The main contact button reads "Email me" and the address sits below it as plain text, so it can be selected without an email app. Before publishing, Larissa confirms the facts in About, Experience, Education and Skills, which have no source in the Public Claims table yet. Until then these commits stay local, so anything she rejects can be removed from history.

On tall screens the last sections cannot rise to 76px below the top because the page ends first.
