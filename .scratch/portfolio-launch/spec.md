# Spec: Portfolio launch

Status: ready-for-agent
Target launch: January 6, 2027

This Spec defines what gets built. It wins over the PRD, the screens, the handoff and the prototype. Every change starts here. Terms follow `GLOSSARY.md`.

## Problem Statement

Recruiters and product leaders need to decide whether Larissa is the right person for a Senior Product Manager, AI Products role. Today they have nowhere to confirm four things:

- She communicates well in English.
- She has relevant projects.
- She has solid product experience.
- She can build a product end to end with AI.

Without that evidence, she can be ruled out before the first interview.

## Solution

A public English site with a one-page home and two Case Studies: AI essay grading, and the making of this portfolio. It opens without a form, works on desktop, tablet and phone, and lets a visitor reach the resume, LinkedIn or email quickly.

The second Case Study links to this repository, so visitors can check the Spec-Driven Development (SDD) process for themselves.

## User Stories

### First impression

1. As a recruiter, I want to enter the site without a form, so that I can evaluate the candidate right away.
2. As a recruiter, I want to see the name, role and photo first, so that I know whose site this is.
3. As a recruiter, I want one sentence on how Larissa works, so that I can judge fit in seconds.
4. As a recruiter, I want three highlights near the top, so that I can gauge experience and impact.
5. As a recruiter, I want to open LinkedIn in a new tab, so that I keep the portfolio open.
6. As a recruiter, I want to download the Public Resume, so that I can share it with a hiring manager.
7. As a recruiter, I want a fixed navigation bar, so that I can jump to what I need.

### Evaluation on the home page

8. As a product leader, I want a summary of each Case Study, so that I can choose what to read.
9. As a recruiter, I want a short introduction to Larissa, so that I can consider culture fit.
10. As a recruiter, I want to watch an introduction video when there is one, so that I can hear her English.
11. As a recruiter, I want no empty video player when there is no video, so that the site feels finished.
12. As a recruiter, I want a timeline of roles, newest first, so that I can follow her career.
13. As a recruiter, I want to see her education, so that I can check requirements.
14. As a recruiter, I want soft and technical skills in plain terms, so that I can match them to a job description.
15. As a recruiter, I want email and LinkedIn in one place, so that I can contact her.
16. As a visitor without an email app, I want to select and copy the address, so that I can still write to her.

### Case Studies

17. As a product leader, I want to open a Case Study in the same tab, so that I don't lose my place.
18. As a product leader, I want the role, team and dates at the top, so that I know what Larissa was responsible for.
19. As a product leader, I want outcomes before the story, so that I can decide whether to keep reading.
20. As a product leader, I want clear headings, so that I can skim.
21. As a product leader, I want to read about decisions and trade-offs, so that I can judge product thinking.
22. As a product leader, I want to read what she learned, so that I can see how she reflects.
23. As a product leader, I want to return to the Case studies section, so that I can pick the other one.
24. As a product leader, I want a link to the other Case Study at the end, so that I can continue.
25. As a product leader, I want to share a link to one Case Study, so that a colleague lands on it.
26. As a visitor, I want the browser's back and reload buttons to work, so that nothing surprises me.
27. As a product leader, I want to open the public repository, so that I can verify the SDD process.

### Access and comfort

28. As a phone or tablet visitor, I want a layout that fits my screen, so that I can read without zooming sideways.
29. As a keyboard user, I want to reach everything in visual order with a visible focus, so that I can use the site without a mouse.
30. As a screen reader user, I want meaningful headings and no noise from decoration, so that I can understand the page.
31. As a visitor sensitive to motion, I want animation off when my system asks for it, so that I'm comfortable.
32. As a visitor on a slow connection, I want text to show before fonts and images load, so that I can start reading.

### Privacy

33. As a visitor, I want to accept or decline analytics, so that I control my data.
34. As a visitor who declines, I want the full site anyway, so that my choice has no cost.
35. As a visitor, I want to change my choice later, so that it isn't final.
36. As a visitor, I want a short privacy notice, so that I know what is measured.

### Larissa

37. As Larissa, I want a different link per application, so that I know which ones brought visits.
38. As Larissa, I want to see which sections and Case Studies people open, so that I can improve them.
39. As Larissa, I want every fact checked before publishing, so that nothing contradicts my resume.
40. As Larissa, I want only Public Claims on the site and in the repository, so that I respect my employers' confidentiality.
41. As Larissa, I want my phone number off the site, so that I avoid spam.
42. As Larissa, I want to launch without the video if needed, so that the date holds.
43. As Larissa, I want free hosting, so that the site costs nothing to run.
44. As Larissa, I want all code written by AI from this Spec, so that I can show SDD honestly.

## Implementation Decisions

### Architecture

- A static site on GitHub Pages at `larissaalbanolopes.github.io`. No server, database or form.
- New code, written by AI from this Spec. The prototype is a visual reference only.
- Plain HTML, CSS and JavaScript with no build step. The site is small, and fewer tools mean less to maintain.
- The repository is public (ADR 0001). Only the site itself is served at the public address. Specs, tickets and tests stay readable in the repository.
- Fonts are served by the site, so opening a page sends nothing to another company.
- Commits use GitHub's private email address.

### Home

The sections appear in this order:

| Section | Content |
|---|---|
| Navigation | Logo and name, Work Cases, About me (goes to How I work), Get in touch |
| Opening | Photo, "Hi, I'm Larissa.", role, positioning sentence, buttons |
| Highlights | Two career cards with sun-colored numbers, then three impact cards with blue numbers. No visible group titles |
| Work Cases | Two cards, each with summary, result and "Read the case study" |
| How I work | Six principles, optional video |
| Experience | Timeline, newest first. Each description shows two lines and expands on click |
| Education | Timeline, newest first |
| Skills | "Why work with me": soft skills, technical skills and languages |
| Contact | "Let's talk" and an invitation. Email as the main action, plus LinkedIn |
| Footer | Copyright with the launch year, "São Paulo, Brazil", privacy notice, cookie settings |

- **Role:** "Senior Product Manager"
- **Positioning sentence:** "I'm a Senior Product Manager based in São Paulo, Brazil, with 9+ years in digital products. I started in UX Research and UX Design, and for nearly 5 years I've led products end-to-end, from discovery and roadmap to delivery and go-to-market."
- **Opening buttons:** See my work, How I work, Get in touch. Below them: LinkedIn and Download resume.
- **Highlights:**
  - "9+" years of experience in product discovery
  - "~5" years leading products end-to-end
  - "100% to 0" development work to launch a new brand homepage
  - "10" cross-functional teams brought together to launch a new product
  - "80%" CSAT for an AI-powered solution, in the latest month

### Case Studies

Both use the screens' visual design with this structure: title and subtitle, facts (role, team, dates), outcomes, problem, clients and users, constraints, process, decisions and trade-offs, results, what I learned.

| | Case Study 1 | Case Study 2 |
|---|---|---|
| Title | AI essay grading that keeps teachers in control | A portfolio built end-to-end with AI |
| Subtitle | How we brought AI to essay grading for Brazil's national college entrance exam (ENEM). | How I created my portfolio from scratch, from discovery to delivery, using AI and Spec-Driven Development (SDD). |
| Address | `#case-1` | `#case-2` |
| Role | Product Manager, from discovery through post-launch | Product Manager. I coordinated every stage and used AI to carry out the work. |
| Team | Design, Engineering, AI and Data, with Assessments, Pedagogy and Marketing | Personal project: just me and AI |
| Dates | Second half of 2025 to 2026. Launched in March 2026. | December 2026 to launch |

- Case Study 2 links to this repository. It describes the open site as a decision: easy access over knowing each visitor's name.
- Case Study 2 reports only what has happened. Eval and user test results are added after they run.
- No dashed placeholder box or Draft banner goes live.

### Public Claims

- For Arco, numbers appear only as percentages. Volumes, school counts and user counts stay out. Dates are allowed. Larissa approved one exception: "10 cross-functional teams" in Highlights.
- Refer to "two learning systems" rather than naming Arco's brands.
- PagBank figures may stay as shown on the screens.
- The same rules apply to the site, the Public Resume, images, tickets and commit messages.

Each claim needs a source checked by Larissa. These were confirmed on December 6, 2026:

| Claim | Where | Source checked |
|---|---|---|
| 9+ years in digital products and discovery | Opening, Highlights, Skills | Confirmed by Larissa |
| ~5 years leading products end-to-end | Opening, Highlights | Confirmed by Larissa |
| 10 cross-functional teams brought together to launch a new product | Highlights | Confirmed by Larissa |
| 80% CSAT in the latest month | Highlights, Case Study 1 | Confirmed by Larissa |
| 80% of partner schools adopted AI grading, nearly 50% of users used Quick Shortcuts in H1 2025, 63% adopted preferred accounts | Experience | Confirmed by Larissa |
| 90% of AI-suggested scores kept by teachers | Experience, Case Study 1 | Confirmed by Larissa |
| Development work to launch a new brand homepage went from 100% to 0 | Highlights, Experience | Confirmed by Larissa |
| Adoption 40% above target | Case Study 1 | Confirmed by Larissa |
| More than 98% of schools that graded essays used AI | Case Study 1 | Confirmed by Larissa |
| 70% of schools in one learning system that used AI in the second practice exam came back for the third | Case Study 1 | Confirmed by Larissa |
| 71% top satisfaction rating against a 75% target, from a small sample | Case Study 1 | Confirmed by Larissa |
| PagBank: 25M+ active Pix keys, 12M+ unique users, R$20B+ processed per month and 59% of cash-in through phone keys | Experience | Larissa's LinkedIn |

A claim without a source is removed, and the site launches without it. A removed highlight is replaced with "4+ years in product management".

### Navigation between home and Case Studies

| Action | Result |
|---|---|
| Read the case study | The Case Study opens in the same tab, at the top, with focus on its title |
| Back to main page | Home, at Work Cases, 76px below the top |
| Next | The other Case Study, at the top |
| A navigation link | Home, at that section |
| Logo | Home, at the top |
| Browser back | Previous page in history |
| Reload or direct link | The same Case Study, without showing the home first |
| Unknown address | Home |

The tab title changes with each Case Study and returns to the original on the home.

### Resume, video and contact

- **Public Resume:** English PDF, only Public Claims, no phone number. If the file is missing, the link looks disabled and shows "Resume coming soon". Launch requires the file.
- **Video:** with a YouTube link, a 16:9 cover loads the player on click. While loading it shows progress. After 8 seconds without a response it shows "Video unavailable" and a YouTube link. Without a link, there is no player and About uses one column.
- **Contact:** no phone number anywhere.

### Analytics and privacy

- Google Analytics loads only after the visitor accepts. Accept and decline have equal weight. A decline loads nothing from Google Analytics.
- The choice is remembered and can be changed from the footer.
- Each application link carries an opaque campaign code, never a person's or company's name.
- No personal data goes to analytics.
- A free Looker Studio dashboard shows what is viewed and clicked most.

| Event | When |
|---|---|
| Opening click | A button or link in the opening is used, with its name |
| Section view | A home section is seen |
| Case open | A Case Study opens, with its number |
| Case read | A reader reaches 25, 50, 75 and 100% |
| Video play | The player starts |
| Contact click | Email or LinkedIn in Contact is used |

### Visual design

Dark theme only: sea, sun and sky.

| Token | Color | Use |
|---|---|---|
| bg | #10151C | Background |
| bg2 | #151D28 | Secondary background |
| card | #18212D | Cards and panels |
| line | #283546 | Borders |
| text | #EEF3F8 | Text |
| muted | #A3B1C2 | Supporting text |
| blue | #6CC5F7 | Actions and numbers |
| sea | #3B8FE0 | Name gradient |
| sun | #FFCB52 | Hover, focus and sun |
| red | #F2594B | Small points only |
| onblue | #08192A | Text on blue |
| onsun | #241800 | Text on sun |
| sea1 | #14395C | Top of the sea |
| sky2 | #17293D | Base of the sky |

| Use | Font | Size |
|---|---|---|
| Home title | Space Grotesk 700 | 34 to 64px, fluid |
| Case Study title | Space Grotesk 700 | 34 to 56px, fluid |
| Section title | Space Grotesk 700 | 28 to 40px, fluid |
| Card, panel and job titles | Space Grotesk 700 | 26, 22 and 20px |
| Number | Space Grotesk 700 | 34px |
| Text | Inter 400 | 16px, line height 1.65 |
| Button | Inter 600 | 14px |
| Label and date | JetBrains Mono | 13px |
| Symbols | Noto Sans Symbols 500 | 18px |

- **Corners:** cards and covers 22px; panels, numbers and video 16px; toast 14px; buttons fully round.
- **Covers:** the illustrations from the screens. Case Study 1 uses the sea; Case Study 2 uses the constellation.
- **Fallbacks:** a silhouette if the photo fails, a sea1 background if a cover fails, and system fonts if fonts fail. The layout does not move.

### States

| Component | Hover (mouse only) | Pressed |
|---|---|---|
| Primary button | sun background, onsun text, rises 2px | #4FB3EC background, scale 0.98 |
| Secondary button | sun border, rises 2px | bg2 background, blue border, scale 0.98 |
| Navigation link | text color, bg2 pill | card pill |
| LinkedIn and resume links | blue text | sea text |
| Case Study card | blue border, image at 105% | None. Only the button is clickable |

- **Focus:** 2px sun outline, 3px away.
- **Disabled:** bg2 background, #6E7D90 text, no hover, announced as disabled.
- **Current section:** blue navigation link, announced as current.
- **Toast:** bottom center, 2.6 seconds, announced without taking focus. Repeated clicks restart the same toast.

### Motion

| Element | Behavior |
|---|---|
| Three waves | Drift sideways without a visible restart, in 22, 30 and 38 seconds |
| Sun | Descends 0.3px per pixel scrolled, up to 190px, and rises on the way back |
| Sun reflection | Five lines shrink and fade over 3 seconds, back and forth |
| Zodiac wheel | Swings from -14 to 14 degrees in 24 seconds, with Aries in red starting at the top |
| Stars | Fade between 0.7 and 0.15 opacity over 3 seconds |
| Blocks | Fade in and rise 18px once, when 8% visible |
| Reduced motion | No animation. All content visible from the start |

### Responsive layout

Content is at most 1120px wide, with 24px side margins, or 16px up to 720px.

| Up to | Change |
|---|---|
| 1060px | Sun shrinks from 300 to 220px |
| 960px | About in one column, constellation hidden, sun centered at 200px |
| 860px | Navigation becomes a Menu button that lists the same links. Case Study cards stack, image first |
| 720px | Highlights, skills and beliefs in one column. Facts in two columns. Photo 76px instead of 104px |
| 420px | Name in navigation at 14px |
| 359px | Logo only |

### Writing

- English, in a tone that is neither too formal nor too casual.
- No em dashes or en dashes. Date ranges use "to".
- No Portuguese words, except proper names such as São Paulo, Arco Educação, ENEM, LGPD and Pix.

## Testing Decisions

### One seam: the site in a real browser

Tests open the site as a visitor would and check what that visitor sees and can do. They never depend on how the code is organized. Google Analytics and YouTube are simulated, so tests can check requests and failures without the real services.

One command runs all browser tests and the writing check, at 1440, 768 and 390px. Work on a ticket starts with a failing test. The opening's tests, written in ticket 01, set the pattern for later tickets.

### Acceptance criteria

1. The navigation table above holds in full.
2. Nothing scrolls sideways from 320 to 1920px wide.
3. The site matches this Spec at 1440, 768 and 390px. The screens guide the look wherever this Spec is silent.
4. Everything works by keyboard, in visual order, with visible focus.
5. Buttons are at least 44px tall. Text contrast is at least 4.5:1, except disabled text.
6. Each view has one visible main title, with headings in order. The photo has alternative text, and decoration is hidden from screen readers.
7. With reduced motion, nothing moves and all content is visible.
8. Before consent and after a decline, no request goes to Google Analytics. After consent, each event above is sent once per action.
9. Without a video link, no player or "coming soon" message appears.
10. Email, LinkedIn, resume and repository links work.
11. The phone number, Draft banner and placeholder boxes appear nowhere.
12. At 200% zoom, nothing is cut off.
13. With JavaScript off, the whole home is visible. Case Studies may be unavailable.
14. The site works in Chrome, Safari, Firefox and Edge, and on a real iPhone and Android phone.

### Evals

The first three block launch.

| Eval | Method | Passes when |
|---|---|---|
| 1. Factual accuracy | AI lists every fact, and Larissa checks each against a source | 100% sourced, all Public Claims |
| 2. Writing rules | Automatic check of all site text | Zero errors |
| 3. Functionality | Browser tests on desktop, tablet and phone sizes | 100% pass |
| 4. Proof of skills | An AI reviewer looks for a concrete example of each requirement: AI from start to finish, English, Agile and UX, data-driven prioritization, data analysis, cross-functional leadership | Every requirement has proof |
| 5. English and tone | An AI reviewer rates naturalness, clarity, formality and absence of AI-sounding text, 1 to 5 | 4 or more on each |
| 6. Recruiter reading | An AI reviewer sees only the home and names role, seniority, specialty and strengths | 9 of 10 rounds correct |

AI reviewers run in a separate conversation. If they disagree with people, people win.

### User testing

Three people review the site: a recruiter, a technical product manager and a peer who works abroad. Between them they use a computer, a tablet and a phone. Success is a rating of 4 or 5 out of 5 from each.

### Ready to launch

- Both Case Studies and all home sections are complete.
- Every acceptance criterion passes.
- Evals 1 to 3 pass, and results for 4 to 6 are recorded.
- User testing meets its target.
- The Public Resume is available.
- Analytics receives events, and the dashboard shows them.

## Out of Scope

- Portuguese version
- Login and Pix Case Studies, which come later
- Name and email form, and visitor notifications
- Case Studies as PDF
- Custom domain
- Light theme
- Hand-written code

## Further Notes

### Larissa provides

- Review of the Public Resume
- A Google Analytics property and Looker Studio access
- The introduction video, optional for launch
- The process diary, which feeds Case Study 2

### Changes from the PRD and screens

| Topic | Before | Now |
|---|---|---|
| Access | Name and email form | Open site |
| Case Studies | Login and Pix on the screens | Essay grading and this portfolio |
| Numbers | Mixed and contradictory | Public Claims only |
| Contact | Email, phone and LinkedIn | Email and LinkedIn |
| Missing video | "Coming soon" | No player |
| Resume | Current resume | Public Resume |
| Opening sentence | Generic line | People-first positioning |
