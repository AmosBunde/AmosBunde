# 02 Flows

Rewritten on 2026-12-23 for issue #15 as redirected by the owner (PRD decision D-20). The flows of the earlier direction (command bar to page sections, collapsed sections, first-screen list) are withdrawn with it. Criteria are those of `01-prd.md`, AC-30 to AC-56. Issue #17 added F-10 and AC-57. Issue #19 (2026-12-26) adds F-11, amends F-1, F-5, F-6 and F-8, adds AC-58 and AC-59, and changes the title and the mission text that the header shows and that its alt text carries. Issue #21 (2026-12-26) adds F-12 and AC-60, amends F-6, F-8 and F-10, and changes the role and the location that the header shows and that its alt text carries.

## F-1. Visitor opens the profile, desktop, light theme

1. The visitor opens `https://github.com/AmosBunde`. GitHub renders `README.md` of the repository `AmosBunde/AmosBunde` on the profile page.
2. The browser does not report a dark colour scheme, so `<picture>` falls through to `<img>` and loads `assets/header-light.svg`, 400 px wide, centred.
3. The window, its title and the first prompt are shown at once with a caret. `whoami` is typed one character at a time. Its output appears: the name, the title line in two rows, and the five keys with their values, of which the role, the experience and the education each take two rows.
4. The second prompt appears with the output. `cat mission.txt` is typed and the mission appears, two sentences on five lines, followed by a last prompt and a cursor. The cursor goes off once and returns. All motion has ended 3.26 seconds after the start.
5. Under the header the visitor sees four buttons in the light theme: `[ resume.pdf ]`, `[ iam-amos.io ]`, `[ linkedin ]`, `[ orcid ]`.
6. Below them: the summary paragraph, the seven studies, the three pieces of infrastructure work, the experience, the stack table, the writing list and the education section with two closed blocks.

Failure paths:

- The header image fails to load. The browser shows the alt text of PRD Appendix B, which carries every word of the header. The rest of the page is unaffected.
- A button image fails to load. Its alt text (`resume.pdf`, `iam-amos.io`, `linkedin` or `orcid`) is shown as a text link to the same target.
- The browser does not apply the style sheet inside the image, or does not animate. The image shows its resting state: all 20 lines, no typing caret, a steady cursor.
- The visitor's default monospace face is wider than usual. Lines are budgeted for an advance of 0.62 of the font size (`05-design-brief.md`, "Line budget"), so no line reaches the window edge.

## F-2. Visitor opens the profile, dark theme

1. As F-1, but the browser reports `prefers-color-scheme: dark`. `<source>` matches and `assets/header-dark.svg` and the four `assets/btn-*-dark.svg` files load.
2. Content, layout and motion are identical to F-1; only colours differ (AC-52, AC-44).

Failure path: GitHub's theme is dark while the operating system is light, or the reverse. `<picture>` follows the browser's reported scheme, as GitHub documents for README images. Both images have their own window background and border, so either is legible on either page background.

## F-3. Visitor on a narrow screen, about 360 px

1. The README column is about 290 to 330 px wide. The header has `width="400"` and no `height`, so GitHub's `max-width: 100%` scales it to the column.
2. At 286 px or wider the 14-unit type renders at 10 px or more. Every line can be read without zooming (AC-54).
3. The buttons keep their own widths. `[ resume.pdf ]` and `[ iam-amos.io ]` share the first row (134 + 142 px and one space), `[ linkedin ]` and `[ orcid ]` the second. Wrapped rows are centred.
4. Paragraphs and lists wrap. The stack table, if wider than the column, scrolls inside its own box; the page itself does not scroll sideways.

Failure paths:

- The column is narrower than 280 px. The first two buttons wrap onto separate rows; nothing is cut off.
- The client is the GitHub mobile app, which may ignore `prefers-color-scheme` for README images. The light image is shown; it remains legible on a dark background because the window has its own fill and border.

## F-4. Visitor with reduced motion

1. The browser reports `prefers-reduced-motion: reduce`.
2. The rule `* { animation: none !important; }` inside the header's style sheet applies. Every key and output group is at its resting opacity; every typing caret keeps its `opacity="0"`.
3. The visitor sees the complete header from the first frame, with a steady cursor after the last prompt. Nothing moves (AC-50, AC-55).

Failure path: the setting is emulated in developer tools only. Emulation does not reach an SVG loaded through `<img>`, so the header still animates. This is a property of the tool, not of the page; AC-55 names the setting to use.

## F-5. Visitor with a screen reader, or with images off

1. The header is announced as one image with the alt text of PRD Appendix B: each command, then its output, as sentences.
2. The link bar is announced as four links named `resume.pdf`, `iam-amos.io`, `linkedin` and `orcid`.
3. The seven headings are announced as level 2 headings. Each reads as a command and its argument, which names the section: summary, research, infrastructure, experience, stack, writing, education.
4. The summary paragraph gives in text the years of experience and the working method that the header shows as a picture, and names the field. From issue #19 the field it names is AI systems engineering, as the title of the header does (PRD decision D-39). The role, the place and the degrees are given again in the experience and education sections.
5. In the education section the two `<details>` controls are announced as collapsed, with the names "Executive and professional education" and "Courses and certifications".

Failure path: a client that does not support `<details>` shows both blocks open, summary first. No content is lost.

## F-6. Visitor follows a link

1. A button of the link bar opens its target in the same tab: GitHub's page for the resume file, the owner's site, his LinkedIn profile or his ORCID record.
2. A study title in the research section opens that study's public repository. The fifth study has no link; its title is plain bold text (decision D-25).
3. A title in the infrastructure section opens its page: the public repository of the Cold-Restore benchmark, the public repository of the GPU fabric congestion simulator, or the merged pull request #3954 in `apache/iceberg-rust`.
4. The link in the writing section opens `https://iam-amos.io/writing/`.

Failure paths:

- The resume file is renamed or removed in `AmosBunde/resume`. The first button leads to GitHub's "not found" page. The owner restores the file or changes the target through a specification change to PRD Appendices C and F (decision D-30). AC-56 checks the target before merge; nothing checks it afterwards.
- The content of the resume file has not yet been replaced when the page is looked at, because pull request #4 of `AmosBunde/resume` is not merged. The first button opens the earlier content at the same address. The link is not broken at any moment, and nothing in this repository changes when the content does (PRD decision D-44).
- A study repository is made private later. Its link gives a 404 to visitors. The owner removes the link through a specification change to Appendix F and AC-34, as was done for the fifth study.
- An infrastructure repository is renamed or made private, or the pull request page is no longer served. The link gives a 404. The owner changes or removes the item through a specification change to PRD Appendices E, F and G and AC-34.
- A source page of an infrastructure item is edited and a figure on it changes. No test can see this, because no test reads a link target. The page stays true to the sources as read on 2026-12-26 (PRD A-35) until the owner asks for an update.
- LinkedIn shows a sign-in wall to a visitor who is signed out. This is LinkedIn's behaviour and is outside the page.
- LinkedIn shows "Profile Not Found" to a visitor who is signed out. This was seen on 2026-12-23 in the check for AC-56 and is an open finding (PRD A-32): either the profile's public visibility is off or the address has changed. The owner confirms which (plan task T-51). The link is not changed until he does.

## F-7. GitHub's renderer handles the files

1. GitHub sanitises the README HTML. Every tag used is on its allow list (AC-42). `align="center"` on `<p>` is kept; no `style` attribute is used.
2. GitHub serves each SVG through its image proxy inside `<img>`. Scripts, links and outside references inside an SVG would not load; the images contain none (AC-46, AC-44).
3. Headings are code spans, so the dollar sign is not read as the start of a mathematics block (AC-54).

Failure path: GitHub changes its sanitiser and drops `<picture>` or `<source>`. The `<img>` inside still shows the light image. If `<details>` were dropped, its content would show in full.

## F-8. Owner edits the README later

1. The owner edits `README.md` as Markdown on a branch.
2. `ci/test-acceptance.sh` runs in the Checks workflow.
3. An edit that rewords prose without touching a recorded fact, a number, a link, a heading or the section structure passes every test.
4. An edit that removes or alters a recorded fact fails AC-35, which names the string. An edit that adds a number not in the inventory fails the second part of AC-35, which names the number. The owner restores the text, or changes Appendix E through a specification change in the same pull request, after the source of the fact has it: the resume, or for an infrastructure item its own page (PRD A-35).
5. An edit that adds, removes or changes a link target fails AC-36. A link to either private repository fails AC-37 as well.
6. An edit that adds an email address, a telephone number, an outside image or a disallowed tag fails AC-38, AC-41 or AC-42, each naming the offending value.
7. An edit that rewords the list item on the clinical safety fix, moves it, or adds a second item that names the judge-free release gate, fails AC-57. The owner restores the item, or changes its wording through a specification change to PRD Appendix G and AC-57 first.
8. An edit that takes a stated limit out of an infrastructure item fails AC-58, which names the item and the missing words. An edit that changes the opening of the summary, or takes the predictions practice out of it, fails AC-59. An edit that changes the title of the Aga Khan University role fails AC-34 and AC-35.

Failure path: the resume changes and the page is not updated. No test can see this, because the tests do not read the resume. The page stays as it was read from the file of assumption A-20, apart from the departures of PRD decisions D-37 and D-39 and the changes of D-45 to D-47, until the owner asks for an update. From issue #21 the file that the first button opens, under its unchanged name, holds the general resume, a different document from the one the page was built from; PRD A-39 records where the two agree and where they do not.

## F-9. Delivery of this change

On the branch `15-profile-upgrade`, pull request #16:

1. Specification: the six documents in `docs/spec/` are rewritten and committed with the prefix `[spec]`, after the superseded commit `d79fac6`, which stays in the history of the branch. `ci/check-spec.sh` and `ci/check-paths.sh origin/main` pass. The changed sections are listed in a comment on issue #15.
2. The owner reads the specification and the decisions that were marked "to confirm" in `01-prd.md` (D-23, D-24, D-31). Done: he approved the specification on 2026-12-23 with one change, the withdrawal of AC-39 and the deletion of Appendix H (PRD decision D-35), which is made in a further `[spec]` commit.
3. Tests: the tests in `tests/acceptance/` are replaced by tests for AC-30 to AC-53 and committed with the prefix `[test]`. The fixture folder is deleted. At this point the tests fail, because the new images and the new README do not exist yet.
4. Implementation: the ten images, the new `README.md` and the deletion of the two old header images are committed with the prefix `[impl]`. `ci/test-acceptance.sh` passes.
5. The Checks workflow runs the path rules, the specification gate, the unit tests and the acceptance tests on the branch. No workflow file is added or changed.
6. The owner views the branch page on GitHub, the evidence for AC-54 to AC-56 is recorded in the pull request, and he merges.

Failure paths:

- A commit touches a path its prefix does not allow. `ci/check-paths.sh` reports the commit and the path; the commit is redone with the right prefix or split.
- An automated criterion fails after implementation. The implementation is corrected; the tests and the specification are not edited to fit it.
- A manual criterion fails on the branch page: a line overruns the window, the typing reads too fast or too slow, or a caret is left at rest. The SVG is corrected within AC-45 to AC-53, in both themes alike, and the evidence is retaken.
- A link target does not load when checked for AC-56. The target is corrected at its source, or changed through a specification change. The README is not merged with a dead link.
- The owner does not confirm a decision marked "to confirm". The affected text is changed through a specification change before the tests are written against it.

## F-10. Delivery of issue #17

Added on 2026-12-24. The change replaces one list item of the README (PRD decision D-37).

1. Specification: PRD Appendix G carries the new item and AC-57 is defined. Committed with the prefix `[spec]` on the branch `outcome-safety-fix`.
2. Tests: a test for AC-57 is added under `tests/acceptance/` and committed with the prefix `[test]`. At this point it fails on the item's text, because `README.md` still has the earlier wording of that item. Every earlier test still passes.
3. Implementation: the one item in `README.md` is replaced with the text of PRD Appendix G and committed with the prefix `[impl]`. No image changes.
4. `ci/check-spec.sh`, `ci/check-paths.sh origin/main` and `ci/test-acceptance.sh` exit 0, and the Checks workflow is green on the pull request.
5. The owner reads the item on the branch page and merges.

Failure paths:

- The new item fails an earlier test. It holds no number and no link, and keeps the string `a silent failure missed across four releases`, so AC-34, AC-35 and AC-36 are expected to pass; if one fails, the README is corrected to the text of Appendix G, not the test.
- Part of the earlier wording of that item is found in an image or an alt text. None was found on 2026-12-24 (PRD A-33), and AC-31, AC-44 and AC-47 hold those texts word for word, so it cannot arrive without a specification change to PRD Appendix A, B or C.
- A visitor follows the first button to the resume file and reads the resume's own wording of the item. The file is the owner's, in another repository, and is his to change (PRD A-34). From issue #21 the button opens the general resume, which gives the item by its outcome, in the same words as the page (PRD A-39).

## F-11. Delivery of issue #19

Added on 2026-12-26. The change replaces the summary paragraph, changes one job title, adds one section of three items to the README and replaces the title and the mission in the two header images and in the alt text (PRD decisions D-39 to D-43). The branch `19-ai-systems-heading` was built on the branch of issue #17, which was merged into `main` on 2026-12-26 (pull request #18); its own pull request, #20, is against `main`.

1. Specification: PRD Appendices A, B, D, E, F and G carry the new text, AC-33 to AC-36, AC-54 and AC-56 are amended and AC-58 and AC-59 are defined. Committed with the prefix `[spec]`. The changed sections are listed in a comment on issue #19.
2. The owner reads the specification. Done: he approved it on 2026-12-26 with two decisions, the second title line `Evals, ML Infrastructure and Reliability` and a shorter summary (PRD decision D-43), which are made in a further `[spec]` commit. Nothing in the specification waits on him after that.
3. Tests: the constants of AC-31 and AC-47 (the alt text and lines 4, 5 and 15 to 19) and the constants and tests of AC-33 to AC-36 are amended, and tests for AC-58 and AC-59 are added under `tests/acceptance/`, committed with the prefix `[test]`. At this point they fail, because `README.md` still has six headings, eleven link targets, the earlier summary and the earlier alt text, and the two header images still carry the earlier title and the earlier mission. Every test of a criterion that did not change still passes.
4. Implementation, in the same pass: in both header images the text of lines 4, 5 and 15 to 19 is replaced with that of PRD Appendix A, with no other change to either file, and `README.md` is changed to the text of PRD Appendix G. Committed with the prefix `[impl]`, so that the title, the mission and the summary arrive together.
5. `ci/check-spec.sh`, `ci/check-paths.sh origin/main` and `ci/test-acceptance.sh` exit 0.
6. The owner opens the pull request. On the page of the branch the seven headings, the three new links and the summary are checked by eye (AC-54, AC-56), the result is recorded in the pull request, and he merges.

Failure paths:

- The new line 5 is seen to run close to the window edge in a wide monospace face. It is budgeted at the widest advance and ends at x 363.2 against a limit of 384 (PRD A-36), so this is not expected; if it is seen on the branch page, both header files are corrected alike within AC-45 to AC-53 and the evidence is retaken, as in F-9.
- A figure in an infrastructure item is found to differ from its source. The source is read again; the item, Appendix E and Appendix G are corrected through a specification change before the tests are written against them.
- A new item or the new summary fails an earlier test, for instance the number check of AC-35 or the link set of AC-36. The README is corrected to the text of Appendix G; if the appendix itself is at fault, it is corrected through a specification change, and the test is not edited to fit the page.
- The clinical safety item changes by accident while the Aga Khan University line is edited. AC-57 fails and the item is restored to its text.

## F-12. Delivery of issue #21

Added on 2026-12-26. The change gives the location as the city and country only, gives the present role its title `Head of Data and Applied AI` and corrects three earlier job titles (PRD decisions D-45 to D-48). The first button is not changed: the resume file keeps its name, and its content is replaced by the general resume in `AmosBunde/resume` (PRD decision D-44). The branch `21-resume-and-titles` is built on `main`, where issue #19 is merged.

1. Specification: PRD Appendices A, B, D, E and G carry the new text and AC-60 is defined. Committed with the prefix `[spec]`. A first `[spec]` commit gave the first button a new target; a second restores the target of `main` after the owner's decision that the file keeps its name. `ci/check-spec.sh` and `ci/check-paths.sh origin/main` pass.
2. Tests: the constants of the header lines, the alt text, the role openings and the fact strings are amended, and tests for AC-60 are added under `tests/acceptance/`, committed with the prefix `[test]`. The constants of the link bar and of the link targets are as on `main`. At this point 11 of the 148 tests fail, because `README.md` and the two header images still carry the earlier role, location and titles, and 137 pass.
3. Implementation, in one pass: in both header images the three rows of lines 6, 7 and 8 are changed as `03-trd.md`, Interface 4, gives them, with no other change to either file, and `README.md` is changed to the text of PRD Appendix G. Committed with the prefix `[impl]`, so that the alt text and the images never differ. No button image changes.
4. `ci/check-spec.sh`, `ci/check-paths.sh origin/main`, `ci/test.sh` and `ci/test-acceptance.sh` exit 0.
5. On the page of the branch, in the light and in the dark theme and at 360 px, the role on its two rows and the location on the row below are read against PRD Appendix A, and the first role line, the sixth role line and the "Earlier" line against PRD Appendix G (AC-54). The first button is followed and its target loads (AC-56).
6. The owner merges this change. Pull request #4 of `AmosBunde/resume`, which replaces the content of the resume file, is merged by the owner before or after it; neither waits on the other. Once it is merged, the first button is followed again and the general resume is seen at the unchanged address, and that is noted in the pull request of this issue or on the issue.

Amendment of 2026-12-26 (PRD decision D-49). The owner added three corrections in a comment on the issue, and they are delivered on the same branch before the merge of step 6:

7. Specification: PRD scope item 10 (e), D-49, AC-61 and AC-62 are written, and Appendices D, E and G carry the three lines. Committed with the prefix `[spec]`.
8. Tests: the fifth role opening and three fact strings are amended in `tests/acceptance/_spec.py`, and tests for AC-61 and AC-62 are added, committed with the prefix `[test]`. At this point the tests of AC-34, AC-35, AC-61 and AC-62 fail, because `README.md` still carries the earlier wording of the three lines, and every other test passes.
9. Implementation: the three lines of `README.md` are changed to the text of PRD Appendix G, committed with the prefix `[impl]`. No image changes.
10. The four scripts of step 4 exit 0, and the three lines are read on the page of the branch against PRD Appendix G and noted in the pull request.

Failure paths:

- Pull request #4 of `AmosBunde/resume` is not merged when this change is. The first button opens the earlier content of the file until it is. The link works throughout.
- The file name of the resume is taken for a description of its content. The file name is historical and is kept because existing links use it; the content is the general resume (PRD decision D-44). The label on the button is `resume.pdf` and does not show the file name.
- The resume file is later renamed or removed in `AmosBunde/resume` after all. The first button then leads to GitHub's "not found" page, as in F-6, and the target is changed through a specification change to PRD Appendices C, F and G.
- After the merge the profile still shows the earlier header picture for a while, with the earlier role and location rows. The two header images keep their file names, so GitHub's image cache can serve the earlier copy until it expires (`04-backend-schema.md`, "Migrations"). The alt text and the body of the README are new at once. Nothing is done; the picture follows by itself.
- A row of the key and value block is drawn on the wrong line, for instance the location above the organisation. AC-47 or AC-60 fails, and both header files are corrected alike.
- The title of the present role is changed in one place and not in another. AC-31, AC-34, AC-35 or AC-47 fails and names the place; the page is corrected to PRD Appendices A, B and G.
- One of the three lines of the amendment is corrected and another word of it is changed with it, or the earlier dissertation title is left beside the new one. AC-61 or AC-62 fails, since each holds its whole line; the line is corrected to PRD Appendix G.
- The resume or the owner's site words one of the three facts differently. No test can see this, as in F-8. The owner's comment on the issue is the source for the page (PRD D-49); the other documents are the owner's to change, outside this repository.
