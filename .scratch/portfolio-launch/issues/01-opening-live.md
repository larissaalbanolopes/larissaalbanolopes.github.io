# 01: Opening live

**Spec:** [Portfolio launch](../spec.md)

**What to build:** A visitor opens the public address and sees the navigation, photo, greeting, role, positioning sentence and buttons, with the animated sun, sea, stars and zodiac wheel. Navigation and opening links whose sections do not exist yet are left out until their ticket adds them. This slice also sets up the browser tests that every later ticket extends.

**Blocked by:** None (can start immediately). Publishing needs Larissa's OK.

**Status:** ready-for-human

- [x] The opening shows the exact role and positioning sentence from the Spec
- [x] LinkedIn opens in a new tab
- [ ] Colors, type, states, motion and responsive changes follow the Spec
- [x] If the photo fails, the silhouette appears and the layout does not move
- [x] With reduced motion, nothing moves and all content is visible
- [x] With JavaScript off, the opening is fully visible
- [x] Nothing scrolls sideways from 320 to 1920px, or is cut off at 200% zoom
- [x] Everything works by keyboard with visible focus, and decoration is hidden from screen readers
- [x] One command runs the browser tests at 1440, 768 and 390px, and they pass
- [x] An automatic check finds dashes and Portuguese words in site text, allowing the proper names in the Spec
- [x] The published files and full git history contain only Public Claims and no phone number
- [x] Opening the page sends nothing to another company, and text stays readable if fonts fail
- [x] Only the site is served at the public address, not the Spec, tickets or tests
- [x] Commits use GitHub's private email address
- [x] Larissa approves before the repository and site become public
- [x] The site opens at `larissaalbanolopes.github.io`

## Comments

The opening is built and all browser tests pass locally. Navigation links, opening buttons and the resume link are left out until their sections and file exist. Button states arrive with the first buttons. Larissa approved publishing on December 6, 2026, and the site is live.

Open: the zodiac symbols scale with the sun, so they are smaller than the 18px in the Spec on narrow screens. Larissa decides whether the Spec or the page changes.
