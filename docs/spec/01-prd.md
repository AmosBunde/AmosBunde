# 01 Product requirements: the profile README as a terminal page built from the resume

Issue: #15, "Rebuild the profile as a terminal page built from the resume". Branch `15-profile-upgrade`, draft pull request #16.

History. Issue #13 (pull request #14, merged) gave the README a terminal-window header and command-style headings. An earlier specification for #15, commit `d79fac6` on this branch, kept the research narrative of that README and restyled it (typed header, command bar, collapsed sections). The owner rejected that direction on 2026-12-23 ("not what I want") and asked for the resume to be mapped onto a terminal-style personal page. This document replaces the content of `d79fac6` in full. Nothing from `d79fac6` was implemented.

Issue #17, "Describe the clinical safety fix by its outcome", branch `outcome-safety-fix`, pull request #18, merged into `main` on 2026-12-26, changes one list item of the README on 2026-12-24. Its parts of this document are scope item 8, the note on the first non-goal, assumptions A-33 and A-34, decisions D-37 and D-38, criterion AC-57 and one line of Appendix G. Nothing else in this document changes.

Issue #19, "Lead the profile with AI systems engineering and add the infrastructure work", branch `19-ai-systems-heading`, pull request #20 into `main`, changes the summary, one job title and the list of sections of the README on 2026-12-26, and changes the mission text of the header (item 5 of the issue, added by the owner on 2026-12-26) and the title of the header. Its parts of this document are scope items 4 and 9, the user "The owner", the first non-goal, assumptions A-35 to A-37, decisions D-21 (one clause) and D-39 to D-43, criteria AC-33, AC-34, AC-35, AC-36, AC-54 and AC-56 as amended, the new criteria AC-58 and AC-59, and Appendices A, B, D, E, F and G, through which AC-31 and AC-47 change what they hold. The owner approved this specification on 2026-12-26 with two decisions, the words of the second title line and a shorter summary (decision D-43); both are carried through this document, and with them lines 4 and 5 of the header and the title in its alt text are specified in full (assumption A-36, now closed).

Issue #21, "Correct four job titles and the location line", branch `21-resume-and-titles`, changes on 2026-12-26 the location and the role in the header, the title of the present role and three earlier job titles. The owner added the title of the present role to the issue on the same day, and decided on the same day that the resume file keeps its name: the first button and its target do not change, and the general resume replaces the content of the file at that address (decision D-44). Its parts of this document are scope item 10, the user "The owner", the first and the last non-goal, a dated note on each of assumptions A-20, A-29, A-34 and A-37, the new assumptions A-38 to A-40, a dated note on each of decisions D-22, D-23, D-27 and D-30, the new decisions D-44 to D-48, the paragraph that opens "Rendering on GitHub", the new criterion AC-60, and Appendices A, B, D, E and G, through which AC-31, AC-34, AC-35 and AC-47 change what they hold. AC-32, AC-36 and AC-56 and Appendices C and F are as they are on `main`. The header keeps its 20 lines, its view box of 400 by 486, its commands, its carets, its cursor and its motion; three of its rows change (assumption A-40).

Amendment to issue #21, of 2026-12-26. In a comment on the issue the owner added three more facts to correct in the same change: the title of the dissertation, the title of the Zealtech Data Solutions role, which loses `(Contract)`, and the Kenya National Examinations Council entry, which gains it. Its parts of this document are scope item 10 (e), the first non-goal, a dated note on each of A-39, D-46 and D-48, the new decision D-49, the new criteria AC-61 and AC-62, the paragraph that opens "Rendering on GitHub", and Appendices D, E and G, through which AC-34 and AC-35 change what they hold. Three lines of `README.md` change and nothing else: no image, no alt text, no link and no heading.

## Problem

The profile README of `AmosBunde/AmosBunde` is the first page a visitor to the owner's GitHub account sees. As merged in #14 it reads as one research essay: a figure, an analysis of error against distance, predictions that failed, open questions, a learning log. It does not say what the owner does, where he has worked, or what he has studied until far down the page, and its content differs from the resume he sends with applications.

The owner wants the page to be his resume, presented as a shell session: who he is, a short block of key facts, one line on how he works, his research, his experience, his skills and his education, with direct links to the resume file, his site, LinkedIn and ORCID.

## Users

| User | What they need from the page |
|---|---|
| Visitor on github.com, desktop, light or dark theme | To learn within a few seconds who the owner is, his present role and field, and to reach the resume, the site, LinkedIn and ORCID in one click; then to read the research and the career history. |
| Visitor on a phone, about 360 px wide | The same, with a header that can be read without zooming and no sideways scrolling of the page. |
| Visitor using a screen reader, or with images turned off | Everything the header shows as text, link buttons with plain names, and headings that make sense read aloud. |
| Visitor who has asked for reduced motion | A static page. |
| The owner | A page whose every statement has a named source: the resume it was built from (assumption A-20) or, where he has decided otherwise (decisions D-37, D-39 and D-45 to D-47), the source named there; whose first button, at the address it has always had, opens his current general resume (decision D-44); and that he can edit as plain Markdown, with no build step and no outside service. |

## Scope

1. `README.md` is rebuilt from the resume (decision D-21). Its full text is Appendix G.
2. Two header images, dark and light, drawn as a terminal window, served through `<picture>`. They show `$ whoami` with the name and title line, a block of five keys and values, and `$ cat mission.txt` with one sentence from the resume summary. The two commands are typed; all motion ends within 5 seconds and is removed under reduced motion.
3. A link bar of four bracketed buttons under the header, each a small image inside a link: `[ resume.pdf ]`, `[ iam-amos.io ]`, `[ linkedin ]`, `[ orcid ]`.
4. Seven sections under command-style headings: summary, research (seven studies), infrastructure (three pieces of work, added by issue #19), experience, stack, writing, education. Executive education and certifications are folded inside two `<details>` elements.
5. The content of the present README that is not in the resume is removed, and the two header images of #13 are deleted (decision D-24).
6. The phone number and the email address of the resume are not on the page (decision D-22). The two resume passages named in decision D-23 are not on the page.
7. Acceptance tests in Python under `tests/acceptance/`, run by `ci/test-acceptance.sh`, written to the criteria below. The tests of #13 are superseded.
8. Issue #17: the fifth item under "Model evaluation and investigation" in the Aga Khan University entry describes the clinical safety fix by its outcome, in place of the earlier wording of that item (decision D-37). The second half of the item, on the judge-free release gate, stays. Every other fact, link, heading and image of the page stays as it is.
9. Issue #19: the page leads with AI systems engineering (decision D-39).
   - (a) The summary paragraph is replaced by the text of Appendix G, which is the owner's (decisions D-42 and D-43). It names evaluation, ML infrastructure and reliability as the work, and keeps the practice of the earlier summary: numbered predictions at the start of each study, and the failed ones reported in the same space as the supported ones.
   - (b) The Aga Khan University role is titled `Manager, Data Infrastructure, AIOps and Cloud Engineering`.
   - (c) A new section, `$ ls ./infrastructure`, directly after the research section, lists three pieces of infrastructure work with figures from their own pages and with their limits (decision D-40).
   - (e) The five mission lines of the header, lines 15 to 19, read as Appendix A gives them, in both header images, at the positions, in the size and in the colour of the lines they replace; the alt text carries the same two sentences joined (Appendix B). This part is specified in full.
   - (d) The title lines of the header, lines 4 and 5, read `AI Systems Engineer` and `Evals, ML Infrastructure and Reliability`, in both header images, at the positions, in the size and in the colours of the lines they replace; the alt text carries `AI Systems Engineer · Evals, ML Infrastructure and Reliability` (Appendices A and B). The second line has 40 characters and fits the line budget of 42, so there is no extra row, and the window, the view box, the number of lines and the motion do not change (assumption A-36, decision D-43). This part is specified in full.

   The resume button and its target, every other role, date and figure, and the clinical safety item of scope item 8 stay as they are.
10. Issue #21: the resume button, the location, the present title and three earlier titles.
   - (a) The first button of the link bar is not changed. It keeps its target, `https://github.com/AmosBunde/resume/blob/main/Amos_Bunde_Resume_ReciprocalResearch_ResearchScientist.pdf`, its label, its two images, its width and its place in the bar. What a visitor finds there changes in the other repository: the content of that file is replaced by the owner's general resume, through pull request #4 of `AmosBunde/resume` (decision D-44). The file name is historical and is kept because existing links use it; the content is the general resume.
   - (b) The location is the city and country only (decision D-45). In both header images the location is one row, `location` with the value `Nairobi, Kenya`, and the row that continued it is gone; the alt text reads `location: Nairobi, Kenya.`; the fact string of Appendix E is `Nairobi, Kenya`.
   - (c) The title of the present role is `Head of Data and Applied AI`, everywhere on the page (decision D-47): in the role row of both header images, in the alt text, in the first role line of the experience section and in the fact string of Appendix E. In the header the value `Head of Data and Applied AI, Inkomoko` is too long for one row, so it is set on two rows of the value column, as the experience and the education values are: line 6 is `role` with `Head of Data and Applied AI`, line 7 is `Inkomoko`, and line 8 is `location` with `Nairobi, Kenya`. The alt text reads `role: Head of Data and Applied AI, Inkomoko. location: Nairobi, Kenya. experience:` and the role line begins `**Head of Data and Applied AI, Inkomoko.** Aug 2026 – Present.`
   - (d) Three earlier job titles (decision D-46): `Data Analytics and Support Engineer, Cropnuts`; `Assistant Research Officer, Redbric Consultancy`; `Health Information Systems Assistant, Ahero Sub-County Hospital (DHIS2/KHIS)`. Dates, places and the bullet under the Cropnuts role stay as they are.
   - (e) Three more corrections, added by the owner in a comment on the issue on 2026-12-26 (decision D-49). The fifth role of the experience section is `Business Intelligence and Analytics Consultant, Zealtech Data Solutions`, without `(Contract)`. In the line "Earlier, 2014–2017" the second entry is `Data Systems Analyst (Contract), Kenya National Examinations Council`. In the first item of the education section the dissertation is `Dissertation (77%): AI-Driven Workload and Energy Optimization for Exascale Scientific Computing.`; the words `Dissertation (77%): ` stay. Dates, places, bullets, the mark and every other word of the three lines stay as they are, and neither header image changes.

   With (b) and (c) together the header keeps 20 lines: one row leaves the key and value block and one row joins it. Lines 6, 7 and 8 are the only lines that change; the view box, the window, every other line, the prompts, the carets, the cursor, the motion and the size of the image in the README stay as they are (assumption A-40). This is specified in full. Every other fact, link, heading and image of the page, the eight button images and the clinical safety item of scope item 8 stay as they are.

## Non-goals

- No fact, number, name, date or claim that is not in the resume. No rewording that strengthens a claim. The exceptions are the wording the owner gave in issue #17 (decision D-37) and the five departures he decided in issue #19 (decision D-39), each with a named source. "The resume" in this line is the file the page was built from (assumption A-20). The changes of issue #21 have their own sources: the location is the general resume's (decision D-45), the three earlier titles follow the owner's site and the general resume (decision D-46), and the title of the present role is the owner's own (decision D-47). The three corrections of the amendment are the owner's own as well (decision D-49).
- No badges, counters, statistics cards, activity widgets or visitor counts.
- No image, font, script or style sheet loaded from outside this repository. No third-party image service.
- No scheduled workflow, and no change to any file under `.github/` or `ci/`.
- No build step, generator script or package manifest at the repository root.
- No change to `analysis/held-out-distance/` or to the other files in the repository root (`netlify.toml`, `theme.toml`, `go.mod`, `preview.png`, the notebooks, `academic.Rproj`, `LICENSE.md`). The README stops linking to the analysis folder; the folder stays (decision D-24).
- No link to a private repository, and no text that names one.
- No text, layout detail, artwork or branding taken from any other person's page. The page uses the general idea of a shell session and nothing more specific.
- No second header for wide screens. No hover or pressed artwork for the buttons: an image in a README cannot respond to the pointer.
- No change to the resume or to `iam-amos.io`. The content of the linked resume file is replaced with the general resume by pull request #4 of `AmosBunde/resume` (assumption A-38), not by this one.

## Assumptions

- A-20. The source of every fact is the file `Amos_Bunde_Resume_ReciprocalResearch_ResearchScientist.pdf` in the public repository `AmosBunde/resume`, branch `main` (108,454 bytes when read on 2026-12-23). Its text was taken with `pdftotext -layout`. The page shown at `https://github.com/AmosBunde/resume/blob/main/Amos_Bunde_Resume_ReciprocalResearch_ResearchScientist.pdf` answered on that date. **Note of issue #21 (2026-12-26).** The file keeps its name and its address, and the first button still opens it. Its content is replaced by the owner's general resume (decision D-44), so the text read on 2026-12-23, from which the page was built, is no longer what the address shows. This assumption stays as the record of where the facts of the page were read. The file name is historical; the present content is that of A-38, and A-39 records how the page stands against it.
- A-21. Repository visibility, read from GitHub on 2026-12-23. Public: `Moved-Minds_what-a-persuasion-score-measures`, `Live-Trace`, `Phantom-Violation_agent-harness-artifact-attribution`, `Reward-Gaming_RL-safety-environments`, `Honest-Mistake_agent-monitor-stress-tests`, `grounding-conditional-eval`, `resume`. Private: `Held-Out_distance-generalization-synthesis`, `Eval-Fleet_training-run-monitor`.
- A-22. `https://iam-amos.io` and `https://iam-amos.io/writing/` answered with status 200 on 2026-12-23. The LinkedIn and ORCID addresses are those already in `README.md` on `main`: `https://www.linkedin.com/in/amos-bunde` and `https://orcid.org/0009-0003-3419-5715`. Both are also printed in the resume.
- A-23. The window title `amos@nairobi: ~`, the commands and the file names in headings (`mission.txt`, `summary.txt`, `experience.log`, `stack.txt`, `education.txt`, `./research`, `./writing`) are presentation. They are not claims and no such files need to exist.
- A-24. GitHub renders README Markdown with no author CSS and no JavaScript, and strips `style` attributes. It serves an SVG from the repository inside `<img>`, where scripts, links and outside resources do not load, and where a `<style>` element with CSS animation and media queries does apply. It chooses between `<source>` and `<img>` inside `<picture>` by `prefers-color-scheme`, keeps `<a>` around `<picture>`, and renders a Markdown list placed after an empty line inside `<details>`.
- A-25. GitHub applies `max-width: 100%` to README images, so an image with a `width` attribute and no `height` shrinks in proportion on a narrow screen. A README cannot choose an image by screen width.
- A-26. At a viewport 360 px wide, GitHub's README column is between about 290 and 330 px wide, depending on the page and the client.
- A-27. The monospace faces in the font stack have a character advance between 0.55 and 0.62 of the font size.
- A-28. `fill-opacity` can be animated with CSS on a `<tspan>`, and `opacity` on a `<rect>` or `<g>`. The complete header is the resting state of the image, so a renderer that ignores the style sheet shows everything, with no typing caret left behind.
- A-29. New images get new file names, so that a cached copy of an old image can never be shown in a new slot. **Note of issue #21.** This holds for the ten images that issue #15 added. The two header images were changed in place by issue #19 and are changed in place again by issue #21, under the same file names, so a cached copy of the earlier picture can be shown for a while after such a merge (`04-backend-schema.md`, "Migrations").
- A-30. GitHub does not turn `#3930` into a link in a README file, so the text "issue #3930" adds no link target.
- A-31. In the resume the row label "Experiments on AI systems" and several role lines are set in two columns or on two lines. The README writes each as one run of text, with the words of the resume and no others (decision D-32).
- A-32. **Open finding, pending the owner's confirmation.** On 2026-12-23 the LinkedIn address of A-22, `https://www.linkedin.com/in/amos-bunde`, showed "Profile Not Found" to a visitor who was not signed in to LinkedIn (recorded in pull request #16 under AC-56). The same address is printed in the resume and used on `iam-amos.io`. It is not known whether the profile's public visibility is off or the address has changed; that is for the owner to confirm (plan task T-51). Until he does, the address stays as it is in Appendices C, F and G, and no criterion changes.
- A-33. On 2026-12-24 the two header images, the eight button images and every `alt` attribute of `README.md` were read against the earlier wording of that item. None of them carries any part of it. In `README.md` on `main` before issue #17 that wording is in one place only, the list item that issue #17 replaces, so that item is the only text of the page that changes. The earlier wording is not reproduced here.
- A-34. The resume of assumption A-20, as read on 2026-12-23, words this item in its own way, and the first button of the link bar opens that file. The file was not read again on 2026-12-24. It is in another repository and is not changed by this issue (non-goal "No change to the resume"). **Note of issue #21.** The first button now opens the general resume, which gives this item by its outcome, in the words of decision D-37 (A-39).
- A-35. The sources of the three additions of issue #19, read on 2026-12-26 through the GitHub API. All three are public, and no test reads them: Appendix E stands in for them, as it does for the resume.
  1. `README.md` of `AmosBunde/Cold-Restore_platform-recovery-topology-benchmark`, branch `main`, 8,380 bytes. It gives: three services; one host with Docker Compose and a three-node k3s cluster with the same images; every deploy, rollback, failure and database restore timed; 50 requests a second arriving; a median of 154 requests failed per deploy with one replica replaced in place (range 126 to 187) and 0 with two replicas behind a proxy and with k3s; point-in-time restores exact in 30 of 30 across two runs; 0 rows lost in 5 of 5 runs when the database and its disk are lost and the log is streamed; 16 predictions committed before any code was written, of which six were supported, seven mixed and three not supported; one 8-core laptop, with the three nodes of the cluster as containers on it; and under "Limits", that the study "says nothing about scale".
  2. `README.md` of `AmosBunde/GPU-Fabric-Congestion-Simulator-Router`, branch `main`, 15,319 bytes. It gives: a deterministic discrete-event simulator for GPU training fabrics with a C++20 core and the routing policy behind one interface; a 64-host Clos fabric, 4:1 oversubscribed, with 20 paired seeds; p99 flow-completion time of 15.9 ms with ECMP and 7.9 ms with congestion-aware flowlet routing, the median unchanged; a learned router, a tabular contextual bandit, that underperforms both baselines; the incast throughput-collapse curve reproduced; a 1024-host ring all-reduce of 2.1 million flows in 5.5 s on one core; and under "Limitations", a simulated fabric at packet-train granularity, not per packet.
  3. Pull request #3954 of `apache/iceberg-rust`, "fix(spec): write view metadata lists in a stable order", opened by the owner, in the state "merged", merged on 2026-12-17. Its description gives: view metadata kept schemas and versions in hash maps and wrote them in iteration order, so two writes of the same view could list them differently; both are now sorted by id; the test reads five schemas and five versions; the change covers the lists only, and the properties and each version's summary still follow hash map order.
- A-36. **Closed on 2026-12-26 by the owner's choice (decision D-43).** The second title line as first decided, `Evaluation, ML Infrastructure and Reliability`, has 45 characters. A full-width line of the header may hold at most 42 (`05-design-brief.md`, "Line budget"), so it could not be set where line 5 is. Of the ways to set it that were put to the owner (a second row, a wider window, shorter words) he chose shorter words: line 5 reads `Evals, ML Infrastructure and Reliability`, which has 40 characters. Worked out from the rules already in this specification, the two lines are set as follows, and nothing else in the image changes:
  1. line 4, `AI Systems Engineer`, 19 characters: one `<text>` at x 16, y 98, in the `text` colour, weight normal. At the widest character advance of A-27 (8.68 units) it ends at x 180.9;
  2. line 5, `Evals, ML Infrastructure and Reliability`, 40 characters: one `<text>` at x 16, y 119, in the `muted` colour. At the widest advance it ends at x 363.2 and at the usual advance of 0.6 (8.4 units) at x 352, against the limit of x 384. It is within the 41 characters that AC-48 allows; the longest line in use is still line 16, with 41;
  3. neither line carries a `textLength`, a `letter-spacing`, a `font-size` or a `font-family` of its own, and nothing in the image is clipped or masked (AC-47), so no width, length or clip value depends on their text;
  4. both lines are output of the first command and sit inside the first output group, which appears at 1000 ms. They are not typed. The 20 keys, the 23 carets, their positions, delays and durations, the 24 delay rules and 5 duration rules of the style sheet, the two output groups and the end of motion at 3.26 seconds are those of `03-trd.md`, "The schedule", unchanged;
  5. the image keeps 20 lines, the view box 400 by 486 and the cursor at x 32.8, y 448. The y of every line, caret and rectangle is unchanged, and so is the rendered type size on a phone (AC-54);
  6. the two new lines have 59 characters where the earlier two had 55, so the title adds 4 bytes to each header file and 4 characters to the alt text. The new mission is 7 characters shorter than the old (D-39), so with both changes each header file shrinks by 3 bytes, from 7,653 to 7,650, and the alt text by 3 characters.

  AC-45, AC-48, AC-50, AC-52 and AC-53 therefore keep their pass conditions, and AC-31 and AC-47 hold the new title through Appendices B and A.
- A-37. The resume of A-20 is not changed by issue #19, and the first button of the link bar still opens it. After this issue the page differs from that file in the summary, in the title of the Aga Khan University role, in the three additions, in the mission of the header and in the title of the header; the file's own title line and its file name still say "Research Scientist". This is the owner's decision (D-39). Pointing the button at another file remains a specification change to Appendices C and F (D-30). **Note of issue #21.** The button still opens the same address, and Appendices C and F are not changed. The file there now holds the general resume (D-44), and A-39 records how the page stands against it.
- A-38. **The general resume (issue #21).** The owner's current general resume is published in the public repository `AmosBunde/resume`, branch `main`, under the file name the repository already had, `Amos_Bunde_Resume_ReciprocalResearch_ResearchScientist.pdf`: pull request #4 of that repository replaces the content of that file and leaves its name and its address as they are. The owner decided this on 2026-12-26 (D-44). The file name is historical and is kept because existing links use it; the content is the general resume. That pull request is separate from this change, and nothing in this repository waits on it: the address of Appendix C answers before and after it. No automated test reads the file, as none reads any link target. Its text was read on 2026-12-26 from the file at the head of that pull request, commit `c341641` (a PDF of 123,342 bytes, text taken with `pdftotext -layout`). Of what this issue uses, it gives:
  1. the title line `AI Systems Engineer · Evaluation, ML Infrastructure, Reliability`;
  2. the location `Nairobi, Kenya`, and nothing after it;
  3. a summary of five sentences;
  4. the Inkomoko role as `Head of Data and Applied AI`, Aug 2026 – Present;
  5. the Aga Khan University role as `Manager, Data Infrastructure, AIOps and Cloud Engineering`;
  6. the Cropnuts role as `Data Analytics and Support Engineer`;
  7. under "Earlier, 2014–2017", `Assistant Research Officer, Redbric Consultancy` and `Health Information Systems Assistant, Ahero Sub-County Hospital`;
  8. under "Selected work: infrastructure", the Cold-Restore benchmark and the GPU fabric congestion simulator, and in its open source entry the fix merged into Apache Iceberg Rust as #3954.

  As read, it holds no match of either pattern of AC-38 and neither `mailto:` nor `tel:`. The owner's site was read on the same day at `https://iam-amos.io/experience/`. It gives `Data Analytics and Support Engineer` for Cropnuts, `Assistant Research Officer` for Redbric Consultancy and `Health Information Systems Assistant` for the hospital at Ahero, and still the earlier title, `Head of Data and AI`, for the present role.
- A-39. **How the page stands against the general resume (issue #21).** The page was built from the file of A-20 and is not rebuilt by this issue. Read against the general resume of A-38 on 2026-12-26:
  1. the heading (D-39, item 1) carries the resume's title, `AI Systems Engineer`. Its second line differs in wording only: the resume has `Evaluation, ML Infrastructure, Reliability` and the page `Evals, ML Infrastructure and Reliability`, shortened so that it fits the window (A-36, D-43);
  2. the summary (D-39, item 2) is the resume's summary word for word, less one clause of its first sentence, on the years spent leading engineers, which the page does not carry. Words are left out and none is added;
  3. the title of the Aga Khan University role (D-39, item 3) is the resume's, word for word;
  4. the three pieces of work of the infrastructure section (D-39, item 4) are all in the resume: the first two under "Selected work: infrastructure" and the third in its open source entry. The page says more about each than the resume does, and the source of its figures is still each item's own page (A-35);
  5. the mission of the header (D-39, item 5) is not in the resume. It remains the owner's own two sentences; the resume states the same practice in the last sentence of its summary;
  6. the location (D-45) is the resume's;
  7. the three earlier titles (D-46) are the resume's, with one difference: the page keeps `(DHIS2/KHIS)` after the name of the hospital, as it had it, and the resume does not print it;
  8. the item on the clinical safety fix (D-37) is in the resume in the owner's outcome-level words, the same as the first half of the item that AC-57 holds;
  9. the title of the present role (D-47), `Head of Data and Applied AI`, is the resume's, word for word. Only the owner's site, `iam-amos.io`, still shows the earlier title.

  So of the five departures of D-39, the first four no longer depart from the general resume in substance and the fifth still does, and issue #21 adds no departure from it. Everything else on the page is as it was read from the file of A-20 on 2026-12-23 and is neither changed nor compared again by this issue. The two documents are not the same text: the general resume is arranged differently, is shorter in places and holds entries the page does not, and the page holds entries the general resume does not, for example the calcium imaging study and the stack table. No criterion compares the page with either file; Appendix E stands in for the sources, as before. Bringing the rest of the page into line with the general resume would be a further specification change and is not part of this issue. **Note of the amendment of 2026-12-26.** The three corrections of D-49 were not read against the general resume or against the owner's site when they were specified; their source is the owner's comment on the issue. The general resume was read again on the same day, after pull request #6 of `AmosBunde/resume` was merged, and it states the three facts in the same words as the page, so they add no departure from it either. Whether the owner's site does is not stated here.
- A-40. **The three changed rows of the header (issue #21, D-45 and D-47).** Worked out from the rules already in this specification: a value of the key and value block starts at x 116.8 and may hold at most 30 characters, and a value that is longer continues on the next row at x 116.8 (`05-design-brief.md`, "Layout" and "Line budget").
  1. `Head of Data and Applied AI, Inkomoko` has 37 characters, seven over the 30 that a value may hold, so it is set on two rows and broken after the comma, which is not drawn, as the comma after `Liverpool` is not: `Head of Data and Applied AI` (27 characters) and `Inkomoko` (8).
  2. Line 6 keeps its element and its place: one `<text>` at y 149 with two `<tspan>` elements, the key `role` at x 16 in the `key` colour and the value at x 116.8 in the `text` colour. Only the text of the value changes. At the widest character advance of A-27 (8.68 units) the value ends at x 351.2, against the limit of x 384.
  3. Line 7 is a `<text>` at x 116.8, y 170, with the text `Inkomoko`, no `<tspan>`, no class and no `fill` of its own, so it takes the `text` colour from the group that encloses it. This is the form of the continuation rows of lines 10 and 12. It stands where the location row stood. At the widest advance it ends at x 186.2.
  4. Line 8 is the location row, moved down by one line step of 21 units and otherwise unchanged: one `<text>` at y 191 with the key `location` at x 16 in the `key` colour and the value `Nairobi, Kenya` at x 116.8 in the `text` colour. It stands where the continuation of the location stood, and that continuation, a `<text>` at x 116.8, y 191, is removed.
  5. In document order the three elements are the role row, its continuation and the location row. All three are inside the first output group, after line 5 and before line 9, appear with it at 1000 ms and are not typed. None has a class, a caret or a key.
  6. The count of `<text>` elements stays at 20, so no later line changes its number, its `x` or its `y`: the experience rows are still lines 9 and 10 at y 212 and 233, the second command is still line 14 at y 326 and the mission is still lines 15 to 19. The rows of the key and value block still step by 21 from y 149 to y 296, with no row left empty.
  7. The lines that hold a key and a value are now 6, 8, 9, 11 and 13, where they were 6, 7, 9, 11 and 13. The longest value in use is line 9, `12 years building production`, with 28 characters, where it was line 6 with 29.
  8. Nothing else in the image changes: the view box of 400 by 486, the window outline, the title bar, the separator and the window dots; the 20 keys, the 23 carets and their positions, delays and durations; the cursor at x 32.8, y 448; the two output groups; the 24 delay rules and 5 duration rules; and the end of motion at 3.26 seconds. The style sheet is the same, byte for byte.
  9. In `README.md` the header `<img>` keeps `width="400"` and no `height` (AC-30). The image has the same size and proportions as before, on a desktop and on a phone, and its type renders at the same size (AC-54).
  10. The value of line 6 is two characters shorter and the continuation row ten characters shorter than the text it replaces, so each header file goes from 7,650 to 7,638 bytes. The alt text goes from 524 to 511 characters, and `README.md` from 14,340 to 14,345 bytes with all the changes of this issue: the alt text is 14 bytes shorter and the four job titles together are 19 bytes longer.

  AC-45, AC-48, AC-49, AC-50, AC-51, AC-52 and AC-53 therefore keep their pass conditions, AC-31 and AC-47 hold the new text through Appendices B and A, and AC-60 holds the three rows.

## Decisions

All dated 2026-12-23. D-20 is the owner's. The others are choices made inside his direction and are open to his correction; those marked "to confirm" change what a visitor reads and needed his answer before merge; his approval of 2026-12-23 (D-35) is that answer.

- D-20. **Direction (owner).** The README is rebuilt from the resume as a terminal-style page. The research-narrative direction of commit `d79fac6` is withdrawn: its typed three-command header, its command bar of `[ studies ]`, `[ writing ]`, `[ contact ]`, `[ cv ]`, its first-screen block and its ten collapsed sections are not built. Its decisions D-1 to D-13 and assumptions A-1 to A-19 no longer apply; the ones that still hold are restated here under new numbers.
- D-21. **One source.** Every number, name, date and claim on the page is in the resume of assumption A-20, with the exceptions of decisions D-37 and D-39. Appendix E records the exact strings, and criterion AC-35 holds the page to them.
- D-22. **Contact details left out.** The resume's phone number and email address are not on the page, in any image or in any alt text. The criterion that checks this (AC-38) uses patterns, so that neither value is written in this repository. The page links to the resume file, which does carry both; that is the owner's published file and is his to change. **Note of issue #21.** That was the content of the file as read on 2026-12-23 (A-20). The general resume, which is now the content of that file, holds neither, as read on 2026-12-26 (A-38).
- D-23. **House rule on tooling (confirmed, D-35).** The profile does not describe the tools used to produce the work. The tooling lines of the resume are therefore left out of the README text in Appendix G: the last sentence of the resume Summary and the skills row about research automation are left out. No criterion and no list in this repository checks for them (D-35). Kept, because they are subjects of study or course titles and not tooling: "Anthropic's public persuasion dataset", the word "agents" where the studies are about them, and the course "Stanford University, Agentic AI". The linked resume file still carries the two passages. **Note of issue #21.** That was the content of the file as read on 2026-12-23 (A-20). The general resume, which is now its content, has no such sentence in its summary and no such row in its skills, as read on 2026-12-26 (A-38).
- D-24. **Removed content (confirmed, D-35).** These parts of the present README are not in the resume and are removed: the section `$ cat held-out-distance.md` with the distance figure, its caption and its four paragraphs; the studies table and its "Built with" column; `$ cat predictions-i-got-wrong.md`; `$ cat open-questions.md`; the eight-row skills table; the blocks "Production systems I have led", "Open source", "Writing" and "Learning log"; the line on work in progress; `$ cat how-i-work.md`. Deleted files: `assets/terminal-dark.svg` and `assets/terminal-light.svg`. Kept but no longer linked from the README: the folder `analysis/held-out-distance/` with its two figures, which holds code and data and is not an asset of the page.
- D-25. **The private study.** The study "Does error grow with distance from the training data, and the same way for every model?" is listed with its findings and without a link, because its repository `Held-Out_distance-generalization-synthesis` is private. The resume prints that repository's address; the page does not.
- D-26. **Header content.** Two commands, `whoami` and `cat mission.txt`, and 20 text lines (Appendix A). The key and value block has five keys: role, location, experience, education, languages. The mission is one sentence of the resume summary, starting at "every study" with a capital letter (replaced by the owner's two sentences in issue #19, D-39). The dot motif of the #13 header belonged to the distance figure and is dropped, which leaves a palette of seven colours.
- D-27. **Wording of three header values.** "MSc Distinction, Liverpool John Moores University" joins two parts of the resume's education line. "English, Swahili" leaves out "(fluent)" and "(native)", which the education section gives in full. "12 years building production data and AI systems" is cut from the first sentence of the summary. No word is added. **Note of issue #21.** The role value is now the owner's title of 2026-12-26 with the organisation, set on two rows (D-47), and the location value is the general resume's (D-45).
- D-28. **Motion ends within 5 seconds.** WCAG 2.2.2 requires a pause control for motion that starts by itself and lasts longer than 5 seconds, and an image cannot offer one. The schedule in `03-trd.md` ends at 3.26 seconds. Each typed character is its own `<tspan>` on a fixed grid, revealed by a step of `fill-opacity`; the caret is a row of `<rect>` elements, each shown for its own slot. Nothing is clipped, moved or masked.
- D-29. **One compact header for every width.** View box 400 by 486, 14-unit type, lines of at most 41 characters, shown 400 px wide. On a 360 px phone its type renders at 10 px or more. On a desktop it is a small centred window, not a banner across the column.
- D-30. **Link bar.** Four buttons in this order: `[ resume.pdf ]`, `[ iam-amos.io ]`, `[ linkedin ]`, `[ orcid ]` (Appendix C). The resume button opens GitHub's page for the one file named in A-20. That file name is specific to one application, so pointing the button at a later resume is a specification change to Appendices C and F. Each button is as wide as its label needs (134, 142, 116 and 90 px), so that two fit side by side on a phone; the alt text of each is the text on it without brackets. **Note of issue #21.** The target and the two appendices are not changed. The owner decided that the file keeps its name and that its content is the general resume (D-44). The file name is historical and is kept because existing links use it.
- D-31. **Sections and order (confirmed, D-35).** Summary, research, experience, stack, writing, education. The summary section is the resume's Summary without its last sentence (D-23); it gives a screen reader and a visitor without images the same opening as the header. Writing is its own short section, made of the three parts of the resume's skills row "Writing", so the stack table has four rows: the six of the resume less "Writing" and the row about research automation.
- D-32. **How the resume text is set.** Research entries keep the title and the sentences that carry the headline numbers; three passages of method and secondary findings are left out (listed in `05-design-brief.md`, "Content"). Experience entries are complete. Each role is written as one line, "Title, Organisation." followed by dates and place, from the resume's two-line layout. Dates, punctuation inside quoted text and American spellings in titles ("Optimization") are as in the resume.
- D-33. **Criteria renumbered.** AC-1 to AC-27 are withdrawn, and the criteria of this document are AC-30 to AC-56 (AC-39 was later withdrawn, D-35), so that no number has two meanings. The table "Withdrawn criteria" below gives the successor of each. The tests now in `tests/acceptance/` (written for AC-1 to AC-18) and the fixture `tests/acceptance/fixtures/readme-baseline.md` are superseded and are replaced by tests for AC-30 to AC-53 other than AC-39.
- D-34. **Not changed, for the owner's attention.** The resume gives "Aug 2026 – Present" for Inkomoko and "Sep 2022 – Oct 2026" for Aga Khan University, which overlap by three months. The page prints both as the resume has them.
- D-35. **Approval (owner).** The owner approved the specification on 2026-12-23, with one change: criterion AC-39 is withdrawn and Appendix H is deleted, so that the repository holds no list of strings to keep off the page. The number AC-39 and the letter H are not reused. D-23 stands: the two passages stay out of the README text in Appendix G, and AC-30, which holds `README.md` to that text, is what keeps them out. The approval also answers the three decisions that were marked "to confirm" (D-23, D-24, D-31).
- D-36. **Merge (owner).** Pull request #16 will be squash-merged, so `main` receives the whole change as one commit and the commits of the branch are not carried into its history.
- D-37. **The clinical safety fix is described by its outcome (owner, issue #17, 2026-12-24).** The page says that a clinical AI safety defect was identified and resolved, that release controls were strengthened and that residual risk was escalated through clinical governance. It states the outcome and nothing of the earlier wording of that item. The first half of the list item, up to the semicolon, is the owner's wording from issue #17 and replaces the resume's wording; this is the one place where the page does not use the words of the resume (D-21, D-32). The second half, "built a judge-free release gate that caught a silent failure missed across four releases", is unchanged. The item keeps its place as the fifth under "Model evaluation and investigation", so the counts of AC-34 do not change. It holds no number, so the second part of AC-35 is not affected, and Appendix E keeps its 101 strings, none of which comes from the replaced words.
- D-38. **How the change is held.** AC-57 holds the item to its exact text, and requires that it is the only item naming the judge-free release gate, so the earlier wording of that item cannot return beside it. The alt text of the header is already held word for word by AC-31, the 20 lines of the header images by AC-47 and the button labels by AC-44; none of them carries the earlier wording (A-33) and none is edited. The specification, the tests and the plan do not quote the earlier wording or list words from it; they refer to it only as "the earlier wording of that item". This follows the owner's choice in D-35 that the repository holds no list of strings to keep off the page.
- D-39. **The page leads with AI systems engineering, and departs from the resume in five places (owner, issue #19, 2026-12-26).** The README was built from the resume of A-20 (D-20, D-21). From this issue it deliberately departs from that resume in five places and in no other:
  1. the heading. Header lines 4 and 5 read `AI Systems Engineer` and `Evals, ML Infrastructure and Reliability`, at the positions and in the colours of the lines they replace, and the alt text carries `AI Systems Engineer · Evals, ML Infrastructure and Reliability` where it carried the earlier title. The second line was first decided as `Evaluation, ML Infrastructure and Reliability` and was shortened by the owner on 2026-12-26 so that it fits the window (A-36, D-43);
  2. the summary, whose text is in Appendix G (D-42);
  3. the title of the Aga Khan University role, which is exactly `Manager, Data Infrastructure, AIOps and Cloud Engineering`;
  4. three additions that the resume does not hold (D-40);
  5. the mission of the header. Lines 15 to 19 read `I build AI systems and measure how they`, `fail. Predictions are written down before`, `any result, and the ones that failed are`, `reported as plainly as the ones that` and `held.`, at the positions, in the size and in the colour of the present lines 15 to 19, and the alt text carries them joined: "I build AI systems and measure how they fail. Predictions are written down before any result, and the ones that failed are reported as plainly as the ones that held." These are the owner's words, given as item 5 of the issue, and replace the sentence taken from the resume summary (D-26).

  All five departures are specified in this document. The resume button and its target, every other role, date and figure, and the clinical safety item of D-37 are unchanged (A-37).
- D-40. **The infrastructure section (issue #19).** A seventh section, `$ ls ./infrastructure`, comes straight after the research section. It is a list of three items in the form of the research items: a bold title that is a link, then the findings. In order they are the Cold-Restore benchmark, the GPU fabric congestion simulator and the merged fix to Apache Iceberg Rust. The first two titles are the titles their own pages carry; the third names what the fix does. Every figure is from the item's own page (A-35). Each item states its limit in its own text: Cold-Restore ran on one laptop with small services; the simulator is a simulated fabric; the Iceberg fix covers the order of the schema and version lists in view metadata and nothing else. The page makes no claim about scale and none about real GPU hardware. The third link goes to a merged pull request in a public repository that the owner does not own.
- D-41. **How the change of issue #19 is held.** AC-33 holds the seven headings. AC-34 holds the three items, their links and the new opening of the second role. AC-35 holds the facts and numbers, with Appendix E now at 121 strings: the 101 of D-37, less the four that only the earlier summary and the earlier mission carried, plus 24 for this issue (three from the summary, two from the mission and 19 from the three items); three more are changed in place, the title of the header, the opening words of the summary and the title of the Aga Khan University role. The owner's summary of 2026-12-26 (D-43) replaces the three summary strings with three of its own, so the total stays at 121. AC-36 holds the fourteen link targets. AC-31 and AC-47 hold the title and the mission word for word, in the alt text and in both images, through Appendices B and A. AC-58 holds each limit inside its own item, and AC-59 holds the opening of the summary and the predictions practice inside it, in words that are not the mission's. No criterion lists words to keep off the page (D-35).
- D-42. **The summary (issue #19; the owner's text of 2026-12-26, D-43).** It replaces the summary of D-31, which was the resume's. The paragraph in Appendix G is the owner's, given word for word with his approval, and takes the place of a longer paragraph first written for this issue. It has five sentences, in the first person, and every fact in it is elsewhere on the page: the title and field of D-39; the statistics degree and the 12 years (header and education); the evaluation harness and the release gate of the clinical decision support system, which the summary calls a clinical assistant, and its daily use by doctors (Aga Khan University entry); the platform behind about 250,000 transactions a day at 99.95% uptime (Copia Global entry); the timing of deploys, failures and recovery on one host and on Kubernetes (first infrastructure item, whose cluster is k3s); and the study of agents, monitors and evaluation harnesses (research section). Its last sentence keeps the practice of the earlier summary, numbered predictions at the start of each study and the failed ones reported in the same space as the supported ones, and says it in words of its own, so that the summary does not repeat the mission of the header (D-39) word for word. Of the clinical system it says only what was built and that it reached daily use; the item of D-37 remains the one place on the page that speaks of the clinical safety fix, and does so by its outcome. It does not say that he has run GPU clusters or training infrastructure, because no source says so. The two examples of the resume's summary, the persuasion reanalysis and the calcium imaging pipelines, stay on the page as the first two research items.
- D-43. **Approval, with two decisions (owner, issue #19, 2026-12-26).** The owner approved the specification of issue #19 on 2026-12-26 and decided two things with it.
  1. The second title line of the header is `Evals, ML Infrastructure and Reliability`. Lines 4 and 5 stand at the positions, in the colours and in the layout of the lines they replace; there is no extra row and no change to the view box or the window. This closes A-36 and plan task T-59.
  2. The summary is the paragraph now in Appendix G, word for word as he gave it (D-42).

  The mission, the title of the Aga Khan University role, the infrastructure section and the unchanged resume button are approved as they were specified. The two decisions change Appendices A, B, E and G; AC-59, whose strings are now those of the new paragraph; the account of the 121 strings in D-41; and, through the appendices, the text that AC-31, AC-35 and AC-47 hold. They change no other pass condition. AC-45 keeps the view box 400 by 486; AC-48 keeps its limit of 41 characters, which line 5 meets with 40; AC-50, AC-52 and AC-53 are untouched because lines 4 and 5 are not typed (A-36); AC-54 still counts 20 lines. AC-57 is untouched as well: it counts the list items of the experience section that contain `judge-free release gate`, and the summary, which names a release gate, is not in that section, is not a list item and does not contain that string. With nothing left to wait for, the tests, the two images and the README of this issue are delivered in one pass (plan tasks T-60 to T-64).
- D-44. **The resume keeps its file name, and its content is the general resume (owner, issue #21, 2026-12-26).** The issue first asked for the first button to point at a file with a new name. The owner then decided that the resume keeps its existing file name, because existing links use it. The general resume therefore replaces the content of `Amos_Bunde_Resume_ReciprocalResearch_ResearchScientist.pdf` in `AmosBunde/resume`, through pull request #4 of that repository, and the first button of the link bar is not changed in any way: its target, its label `resume.pdf`, its two images, its width of 134 and its first place in the bar are as on `main`. Appendices C and F, the link bar block of Appendix G, and AC-32, AC-36, AC-44 and AC-56 are unchanged. The file name is historical and is kept because existing links use it; what the address shows is the general resume. No file is added or removed at that address, so the link is never broken, this change and that pull request can be merged in either order, and neither waits on the other. Until that pull request is merged the button opens the earlier content, and afterwards the general resume; no automated test fetches the file, as none fetches any link target. A later change of target is still a specification change to Appendices C and F (D-30).
- D-45. **The location is the city and country only (owner, issue #21, 2026-12-26).** The header gives the location as `Nairobi, Kenya` on one row, the alt text gives `location: Nairobi, Kenya.`, and the fact string of Appendix E is `Nairobi, Kenya`, as the general resume has it (A-38). The row that continued the location in the earlier header is removed, and its words are nowhere on the page: they were in the two header images and in the alt text only, and the body of the README never held them. The row it leaves is taken by the role, which now needs two rows (D-47), so the header keeps its 20 lines and no row is left empty.
- D-46. **Three earlier job titles (owner, issue #21, 2026-12-26).** The sixth role of the experience section is `Data Analytics and Support Engineer, Cropnuts`, without the first word it carried. In the line "Earlier, 2014–2017" the third and the fourth entries are `Assistant Research Officer, Redbric Consultancy` and `Health Information Systems Assistant, Ahero Sub-County Hospital (DHIS2/KHIS)`. The three titles are those of the owner's site, `https://iam-amos.io/experience/`, and of the general resume (A-38); the file of A-20 had them otherwise, and the earlier titles are not kept on the page. The organisations, the dates, the places, the bullet under the Cropnuts role, the first two entries of the "Earlier" line and `(DHIS2/KHIS)` stay as they are. The counts of AC-34 do not change. No number is added or removed, so the second part of AC-35 is not affected. **Note of the amendment of 2026-12-26.** The second entry of the "Earlier" line no longer stays as it was: it gains `(Contract)` after its title (D-49). The first entry stays.
- D-47. **The title of the present role (owner, added to issue #21 on 2026-12-26).** The present role is `Head of Data and Applied AI` at Inkomoko, everywhere on the page: the role row of both header images, the alt text, the first role line of the experience section and the fact string of Appendix E. The earlier title is not kept anywhere on the page. This is the owner's word, and the general resume gives the same title (A-38, A-39, item 9). Only the owner's site, `iam-amos.io`, as read on 2026-12-26, still shows the earlier title, and changing it is outside this repository. In the header the value with its organisation is too long for one row and is set on two (A-40): line 6, `role` and `Head of Data and Applied AI`; line 7, `Inkomoko`; line 8, `location` and `Nairobi, Kenya`. In the alt text and in the README the title and the organisation are joined by a comma, as before. The dates, the place and the two bullets of the role stay as they are. The geometry of the three rows is worked out inside the owner's direction and is open to his correction.
- D-48. **How the change of issue #21 is held.** AC-32 and AC-36 are as on `main`: the target of the first button does not change, and the set still has the same fourteen targets. AC-31 holds the alt text, with the role and the location, through Appendix B. AC-47 holds the 20 lines, with the new lines 6, 7 and 8, through Appendix A, in both images. AC-60, which is new, holds the row, the columns and the colours of every line of the key and value block, so that an image with the right words on the wrong rows, or with a row left empty, fails; it also holds that no `<tspan>` of those lines carries a `y` or a `dy`, so a row cannot be moved from inside its line. AC-34 holds the present title and the Cropnuts title through the first and the sixth role opening of Appendix D. AC-35 holds the present title, the location and the three earlier titles through Appendix E, which keeps 121 strings: five are changed in place and none is added or removed. AC-54 is checked again by eye for the parts this issue changes, and for AC-56 the first button is followed again, since what it opens is new. AC-30, AC-32, AC-33, AC-36 to AC-46, AC-48 to AC-53 and AC-56 to AC-59 keep their pass conditions. No criterion lists words to keep off the page (D-35): the alt text and the header lines are held word for word, which is what keeps the removed row and the earlier titles out of them. **Note of the amendment of 2026-12-26.** With D-49, eight strings of Appendix E are changed in place, not five, and the inventory still has 121; AC-34 holds a third role opening, the fifth; and AC-61 and AC-62 are new.
- D-49. **Three more corrections (owner, comment on issue #21, 2026-12-26).** The owner wrote that three more facts are to be corrected in the same change, and approved the wording of each line on the same day.
  1. The dissertation title is `AI-Driven Workload and Energy Optimization for Exascale Scientific Computing`. In the first item of the education section it follows `Dissertation (77%): `, which stays, and is followed by a full stop. The earlier title is not kept anywhere on the page.
  2. The Zealtech Data Solutions role is `Business Intelligence and Analytics Consultant`, without `(Contract)`. The organisation, the dates, the place and the bullet stay.
  3. The Kenya National Examinations Council role was a contract. Its entry in the line "Earlier, 2014–2017" is `Data Systems Analyst (Contract), Kenya National Examinations Council`, in the form the Zubale role line already uses. The other three entries of the line stay.

  The source of all three is the owner's word; they were not read against the general resume or the owner's site when they were specified. The general resume, read afterwards on the same day, states them in the same words (note on A-39). Each fact is stated once on the page: `README.md` was searched on 2026-12-26 for the dissertation, both organisations and the words of the earlier title, and the ten images, the alt text and the link targets hold none of them. The header gives the degree as `MSc Distinction, Liverpool John Moores University` and names no dissertation, so no image changes. The page describes the dissertation work nowhere else; lines 113 and 114 of `README.md` name courses on reinforcement learning and on HPC, which are course titles and stay. The new title holds no digit, and `77` stays in its string, so the number check of AC-35 is not affected. The counts of AC-34 do not change.

  How it is held: AC-34 holds the fifth role opening through Appendix D; AC-35 holds the three facts through three strings of Appendix E, changed in place; AC-61 and AC-62 hold the three lines character for character, so that no other word of them changes with the correction. As D-48 has it, no criterion lists words to keep off the page: equality of the whole line is what keeps the earlier wording out.

## Acceptance criteria

Each criterion names how it is tested. "Automated" means a Python test under `tests/acceptance/` that uses only the standard library and pytest, reads no network and is run by `ci/test-acceptance.sh`. Appendices A to G are part of the criteria. "The ten images" are `assets/header-dark.svg`, `assets/header-light.svg` and the eight files `assets/btn-NAME-dark.svg` and `assets/btn-NAME-light.svg` for the four names of Appendix C.

### README structure

- **AC-30. Header block.** The first element of `README.md` is `<p align="center">` whose only child is one `<picture>`. The `<picture>` contains exactly one `<source>` with `media="(prefers-color-scheme: dark)"` and `srcset="assets/header-dark.svg"`, followed by exactly one `<img>` with `src="assets/header-light.svg"`, `width="400"` and no `height` attribute. The header `<picture>` is not inside an `<a>`. *Test: automated; parse the HTML at the top of the file.*
- **AC-31. Header alt text.** The `alt` attribute of that `<img>` equals the text of Appendix B, character for character. *Test: automated; string equality.*
- **AC-32. Link bar block.** The second element of `README.md`, separated from the header block by one empty line, is `<p align="center">` whose children are exactly four `<a>` elements and nothing else. Taken in order, the four have the `href` values, names and widths of Appendix C. Each `<a>` has no attribute other than `href` and holds exactly one `<picture>`, which contains exactly one `<source>` with `media="(prefers-color-scheme: dark)"` and `srcset="assets/btn-NAME-dark.svg"`, followed by exactly one `<img>` with `src="assets/btn-NAME-light.svg"`, the `alt` and `width` of Appendix C and no `height`. *Test: automated; parse the block.*
- **AC-33. Headings.** The Markdown heading lines of `README.md`, in order, are exactly the seven lines of Appendix D. There is no other heading line, and no heading line is inside a `<details>` element. *Test: automated; collect lines that start with `#` and compare.*
- **AC-34. Sections.** Counting only the lines between one heading and the next (or the end of the file):
  - under `$ cat summary.txt`: exactly one non-empty line, a paragraph;
  - under `$ ls ./research`: a list of exactly seven items and no other non-empty line. Each item starts with `- **`. Items 1, 2, 3, 4, 6 and 7 start with `- **[` and contain exactly one link each, whose targets in order are targets 5 to 10 of Appendix F. Item 5 contains no link and starts with `- **Does error grow with distance from the training data, and the same way for every model?**`;
  - under `$ ls ./infrastructure`: a list of exactly three items and no other non-empty line. Each item starts with `- **[` and contains exactly one link; the targets in order are targets 12 to 14 of Appendix F;
  - under `$ cat experience.log`: exactly seven lines that start with `**`, beginning in order with the seven role openings of Appendix D; exactly two lines that are an italic label (`*Model evaluation and investigation*` and `*Leadership and platform*`); and exactly thirteen list items, distributed after the role lines as 2, 7, 1, 1, 1, 1, 0;
  - under `$ cat stack.txt`: one table with the header row `| Area | Skills |` and exactly four data rows, whose first cells in order are `**Experiments on AI systems**`, `**Statistics and design**`, `**Neuroscience and modelling**` and `**Computing**`;
  - under `$ ls ./writing`: a list of exactly three items and no other non-empty line;
  - under `$ cat education.txt`: a list of exactly two items, then the line `Languages: English (fluent), Swahili (native).`, then exactly two `<details>` elements, not nested and without an `open` attribute. The first begins with `<summary><b>Executive and professional education</b></summary>` and holds a list of six items; the second begins with `<summary><b>Courses and certifications</b></summary>` and holds a list of seven items.

  The file holds no `<details>` element outside the education section. *Test: automated; split the file at heading lines, then count lines by kind.*

### README content

- **AC-35. Resume fact inventory.** Each of the 121 strings of Appendix E occurs in `README.md`. In addition, no number is on the page that is not in the inventory: after removing HTML tags and Markdown link targets from `README.md`, every match of the pattern `\d+(?:[.,]\d+)*` in what remains is a substring of at least one string of Appendix E. *Test: automated; substring search per string, then the number check.*
- **AC-36. Exact link set.** The set of link targets in `README.md` (Markdown links and `href` attributes) equals the fourteen targets of Appendix F, no more and no fewer. *Test: automated; extract and compare sets.*
- **AC-37. No private repository.** Neither `Held-Out_distance-generalization-synthesis` nor `Eval-Fleet_training-run-monitor` occurs in `README.md` or in any of the ten images, compared without regard to case. *Test: automated.*
- **AC-38. No contact details.** `README.md`, and the text content (`<title>`, `<text>` and `<tspan>`) of each of the ten images, contain: no match of the email pattern `[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}`; no match of the telephone pattern `\+?\d[\d ]{8,}\d`; and neither `mailto:` nor `tel:`. *Test: automated; the patterns are applied to the whole README and to the text nodes of each image.*
- **AC-39. Withdrawn.** Withdrawn on 2026-12-23 at the owner's direction (decision D-35). It has no test and no successor, and its number is not reused.
- **AC-40. Earlier content removed.** None of these strings occurs in `README.md`: `held-out-distance`, `distance-dark`, `distance-light`, `analysis/`, `predictions-i-got-wrong`, `open-questions`, `how-i-work`, `technical-skills`, `./background`, `./studies`, `Learning log`, `Built with`, `crop-map`, `Novel-View`, `Tensor-Workload`, `Procedural-Multimodal`, `UdaciMed`, `Agent-Arena`, `terminal-`, `banner-`. *Test: automated.*
- **AC-57. The clinical safety fix is described by its outcome.** Added for issue #17 (decision D-37); placed here with the other content criteria. In the section `$ cat experience.log`, exactly one list item contains the string `judge-free release gate`. That item is the fifth of the seven that follow the second role line, and is, character for character: `- Identified and resolved a critical clinical AI safety defect, strengthened release controls and escalated residual risk through clinical governance; built a judge-free release gate that caught a silent failure missed across four releases.` *Test: automated; count the items that contain the string, then string equality on the fifth item after the second role line.*
- **AC-58. Each infrastructure item states its limit.** Added for issue #19 (decision D-40). In the section `$ ls ./infrastructure`: the first item contains `one 8-core laptop` and `says nothing about scale`; the second item contains `The fabric is simulated` and `no real hardware was measured`; the third item contains `merged as pull request #3954` and `It covers the order of those two lists only`. *Test: automated; take the three list items of the section in order and search each for its two strings.*
- **AC-59. The summary leads with AI systems engineering and keeps the predictions practice.** Added for issue #19 (decisions D-39 and D-42); its strings are those of the owner's paragraph of 2026-12-26 (decision D-43). The one paragraph under `$ cat summary.txt` begins with `AI systems engineer with a statistics background`, and contains each of `I work on evaluation, ML infrastructure and reliability`, `Each study begins with numbered predictions` and `its report gives the failed ones the same space as the supported ones`. It contains neither of the two sentences of the mission as Appendix B gives them, `I build AI systems and measure how they fail.` and `Predictions are written down before any result, and the ones that failed are reported as plainly as the ones that held.`, so the practice is stated there in other words than the header's. *Test: automated; take the one non-empty line of the section, test its start, search it for the three strings, then confirm that neither mission sentence is in it.*
- **AC-41. Images.** `README.md` contains exactly five `<picture>` elements (the header and the four buttons) and no Markdown image syntax. Every `src` and `srcset` value is a relative path that starts with `assets/`, contains no `:`, and names a file that exists. Every `<img>` has a non-empty `alt`. *Test: automated.*
- **AC-42. HTML allowed.** The only HTML tags in `README.md` are `p`, `picture`, `source`, `img`, `a`, `details`, `summary` and `b`. No tag has a `style` attribute or an attribute whose name begins with `on`. *Test: automated; tokenise tags.*
- **AC-43. Files.** The folder `assets/` holds exactly the ten images and nothing else; in particular `assets/terminal-dark.svg`, `assets/terminal-light.svg`, `assets/banner-dark.svg` and `assets/banner-light.svg` do not exist. No file exists under `tests/acceptance/fixtures/`. *Test: automated.*

### Button images

- **AC-44. Button images.** Each of the eight files `assets/btn-NAME-dark.svg` and `assets/btn-NAME-light.svg`, with NAME, LABEL and W taken from Appendix C:
  - parses as XML with root `svg` in the SVG namespace, `viewBox="0 0 W 32"`, `role="img"`, no `width` or `height` on the root, and is at most 2,000 bytes;
  - has `<title>` as its first child, with the text LABEL;
  - meets every prohibition of AC-46, and in addition has no `style` element, no `class` attribute and no `path` element;
  - has exactly one `<text>`, whose text joined with that of its `<tspan>` children, with white space collapsed, is `[ LABEL ]`; its `font-size` is 14, its `font-family` ends with `monospace`, its `text-anchor` is `middle` and its `x` is half of W;
  - has exactly one `<rect>`, filled with the `window` colour of its theme and stroked with the `border` colour; the two brackets are filled with `muted` and the label with `key`; no other `fill` or `stroke` value occurs;
  - has the same element sequence, attributes other than colour, and text as the file of the other theme for the same name.

  *Test: automated; parametrised over the eight files.*

### Header images

AC-45 to AC-53 and AC-60 apply to both `assets/header-dark.svg` and `assets/header-light.svg`.

- **AC-45. Well-formed and sized.** The file parses as XML, has a root element `svg` in the namespace `http://www.w3.org/2000/svg` with `viewBox="0 0 400 486"`, no `width` or `height` on the root, and is at most 20,000 bytes. *Test: automated.*
- **AC-46. Nothing executable or external.** The file contains no `script`, `foreignObject`, `image`, `iframe`, `a`, `use`, `animate`, `animateTransform`, `animateMotion` or `set` element; no attribute whose name begins with `on`; no `href` attribute in any namespace; no `url(` other than `url(#`; no `@import` and no `@font-face`; and no occurrence of `http` other than the one SVG namespace declaration. *Test: automated; walk the element tree and search the source text.*
- **AC-47. Text content.** The file contains exactly 20 `<text>` elements. Taking each in document order, joining its text and that of its `<tspan>` children, collapsing runs of white space and trimming, gives exactly the 20 lines of Appendix A. The file contains no `path` element other than at most one that draws the title bar, and no `clipPath`, `mask`, `filter`, `pattern`, `defs`, `symbol`, `linearGradient` or `radialGradient` element. *Test: automated.*
- **AC-48. Legible type.** Font and colour are set with presentation attributes, not in the style sheet. Every `font-size` value in the file is a plain number of at least 14. Every `font-family` value ends with the generic family `monospace`. Every `x` on a `<text>` or `<tspan>` is between 16 and 384, and every `y` between 0 and 486. No line of Appendix A is longer than 41 characters. The only elements with an `opacity` attribute are the `<rect>` elements of class `caret`, and no element has a `fill-opacity`, `visibility`, `display` or `style` attribute. *Test: automated.*
- **AC-49. Colour.** Every `fill` and `stroke` value in the file is `none` or one of the seven colours of that theme's palette in `05-design-brief.md`, section "Palette". The effective fill of every `<text>` and `<tspan>` (its own `fill`, or the nearest ancestor's) is one of the four text roles: `text`, `prompt`, `key`, `muted`. The fill of every `<rect>` of class `caret` or `cursor` is the `text` colour. Each of the four text colours has a WCAG contrast ratio of at least 4.5 to 1 against both the `window` and the `bar` colour of the same theme. *Test: automated; resolve fills by walking ancestors and compute contrast from the palette constants.*
- **AC-50. Motion bounds.** The file has one `<style>` element. It contains `@media (prefers-reduced-motion: reduce)` enclosing a rule for `*` that declares `animation: none !important`. Outside that block and outside `@keyframes`, every declaration is one of the longhand properties `animation-name`, `animation-duration`, `animation-delay`, `animation-timing-function`, `animation-fill-mode` and `animation-iteration-count`; the `animation` shorthand is not used. The word `infinite` does not occur and every `animation-iteration-count` is `1`. The largest `animation-delay` plus the largest `animation-duration` is at most 5 seconds. `@keyframes` blocks change `opacity` and `fill-opacity` only. *Test: automated; a small parser for the style sheet text.*
- **AC-51. Accessible name inside the image.** The root has `role="img"`. Its first child is `<title>` with the text `Terminal session: Amos Bunde`. *Test: automated.*
- **AC-52. Theme parity.** The two files have the same sequence of element names, the same attributes other than colour, and the same text content. They differ only in `fill` and `stroke` values. *Test: automated; compare the two trees with `fill` and `stroke` values masked.*
- **AC-53. Typed commands.** In this criterion a command is the text after `$ ` in lines 2 and 14 of Appendix A (`whoami` and `cat mission.txt`), a position is a zero-based index into that text with spaces counted, and a delay is the number in an element's `at-N` class, in milliseconds.
  - *Classes.* Every `at-N` class used in the file has a style rule `.at-N` whose only declaration sets `animation-delay` to N milliseconds, and every `for-N` class a rule `.for-N` whose only declaration sets `animation-duration` to N milliseconds. No element has more than one `at-` class or more than one `for-` class.
  - *Keys.* Every character of a command other than a space is the only content of its own `<tspan>` of class `key`. The file has exactly 20 such elements (6 and 14) and no other element of class `key`. Each has one `at-` class and no `for-` class, and an `x` equal to 16 + 8.4 × (2 + position), within 0.05. In document order the 20 delays increase strictly.
  - *Carets.* The file has exactly 23 `<rect>` elements of class `caret`: for each command of length n, one for each position 0 to n, with `x` equal to 16 + 8.4 × (2 + position) within 0.05, `width="8"`, `height="16"`, `y` equal to the `y` of the command's `<text>` minus 13, and `opacity="0"`. Each has one `at-` class and one `for-` class. In document order the carets tile the time from 0 to the delay of the second output group: the first has delay 0, and each caret's delay plus its duration equals the delay of the next caret, or for the last caret the delay of the second output group. For every key at position j, the caret at position j + 1 of the same command has the same delay.
  - *Outputs.* The file has exactly two `<g>` elements of class `out`, each with one `at-` class and no `for-` class. Lines 3 to 13 are inside the first and lines 15 to 20 inside the second; lines 1, 2 and 14 are inside neither. The `$` of line 14 is a `<tspan>` of class `ps` with the same delay as the first output group. The `$` of lines 2 and 20 has no class. The delay of the first output group is greater than the delay of the last key of the first command and less than the delay of the first key of the second; the delay of the second output group is greater than the delay of the last key of the second command.
  - *Cursor.* The file has exactly one `<rect>` of class `cursor`. It is inside the second output group, has no `opacity` attribute, has the same delay as that group and one `for-` class.
  - *Pace.* The first key has a delay of at least 200. Within a command, the delays of successive keys differ by 40 to 250. From the last key of a command to its output group is 150 to 600. From the first output group to the first key of the second command is 200 to 800.

  *Test: automated; read classes from the element tree and times from the parsed style sheet.*
- **AC-60. Rows of the key and value block.** Added for issue #21 (decisions D-45 and D-47, assumption A-40). Lines 6 to 13 of Appendix A are the sixth to the thirteenth `<text>` element of the file in document order, and each has its `y` on the `<text>` element: 149, 170, 191, 212, 233, 254, 275 and 296 in that order, a step of 21 from each to the next.
  - Lines 6, 8, 9, 11 and 13 each hold exactly two `<tspan>` elements and have no `x` on the `<text>`. The first `<tspan>` has `x="16"`, a `fill` in the `key` colour of the theme and the text `role`, `location`, `experience`, `education` and `languages` respectively. The second has `x="116.8"` and no `fill`, and holds the value.
  - Lines 7, 10 and 12 each have `x="116.8"` on the `<text>`, no `<tspan>`, no `class` and no `fill`. Line 7 holds exactly `Inkomoko`.
  - The value of line 6 is exactly `Head of Data and Applied AI` and the value of line 8 exactly `Nairobi, Kenya`.
  - No `<tspan>` of lines 6 to 13 has a `y` or a `dy` attribute, so every line stands on the row its `<text>` gives it.

  *Test: automated; take the 20 `<text>` elements in document order, then for the sixth to the thirteenth compare the `y` and `x` attributes as numbers within 0.05, count the `<tspan>` children, compare their attributes and text, and confirm that none has `y` or `dy`.*

The two criteria that follow are content criteria of the README, added for the amendment to issue #21 (decision D-49); they stand here because they are numbered after AC-60.

- **AC-61. The Zealtech and the Examinations Council titles.** In the section `$ cat experience.log`, the fifth role line is, character for character: `**Business Intelligence and Analytics Consultant, Zealtech Data Solutions.** May 2019 – Jan 2020. Nairobi, Kenya.` The seventh role line, the last non-empty line of the section, is, character for character: `**Earlier, 2014–2017.** Software Developer, SkyTOP Technologies; Data Systems Analyst (Contract), Kenya National Examinations Council; Assistant Research Officer, Redbric Consultancy; Health Information Systems Assistant, Ahero Sub-County Hospital (DHIS2/KHIS).` *Test: automated; take the lines of the section that begin with `**` in order, then string equality on the fifth and on the seventh.*
- **AC-62. The dissertation title.** The first list item under `$ cat education.txt` is, character for character: `- **MSc, Computing and Information Systems, Distinction.** Liverpool John Moores University, Liverpool, United Kingdom, 2024 – 2026. Dissertation (77%): AI-Driven Workload and Energy Optimization for Exascale Scientific Computing.` The string `Dissertation` occurs in `README.md` exactly once. *Test: automated; string equality on the first list item of the section, then a count of the string in the whole file.*

### Rendering on GitHub

AC-54 to AC-56 are checked by eye on the GitHub page of the branch `15-profile-upgrade` and recorded in pull request #16. For issue #19 the parts that issue changes (lines 4, 5 and 15 to 19 of the header in both themes, the seven headings, the three new links and the fourteen targets) are checked again on the page of the branch `19-ai-systems-heading` and recorded in that issue's pull request. For issue #21 the parts that issue changes (lines 6, 7 and 8 of the header in both themes and at 360 px, the first role line, the sixth role line and the "Earlier" line) are checked again on the page of the branch `21-resume-and-titles` and recorded in that issue's pull request. For the amendment the fifth role line, the "Earlier" line and the first item of the education section are read on the same page against Appendix G and noted in the same pull request. The first button is followed again as well: its address is unchanged and loads as before, and what it shows is the general resume once pull request #4 of `AmosBunde/resume` is merged (decision D-44).

- **AC-54. Light, dark and narrow.** The header shows the light image in the light theme and the dark image in the dark theme; in each, after the motion has ended, all 20 lines of Appendix A are visible and no line runs outside the window. The four buttons show in the matching theme, in the order of Appendix C, on one row on a desktop. At a viewport 360 px wide: the page does not scroll sideways; the header image is at least 286 px wide, so that its 14-unit type renders at 10 px or more, and every line can be read without zooming; the buttons are each fully visible at their own width on at most two rows; and the stack table scrolls inside its own box if it is wider than the column. Each of the seven headings shows as a heading with the command in monospace and a visible dollar sign, and none is rendered as mathematics. *Test: manual; three screenshots (light desktop, dark desktop, 360 px) attached to the pull request, with the measured width of the header image at 360 px.*
- **AC-55. Typing and reduced motion.** Without a reduced-motion setting, a fresh load of the branch page shows `whoami` typed one character at a time behind a caret, then its output, then `cat mission.txt` typed and its output; all motion has stopped 5 seconds after the image appears; nothing repeats; and no caret remains other than the cursor after the last prompt. With the browser or the operating system set to prefer reduced motion, a fresh load shows the complete header at once with a steady cursor, identical to the resting picture without the setting. *Test: manual; one screenshot with the setting on and a timed note or recording with it off, with the browsers used (a Chromium browser and Firefox; Safari if one is at hand). Method: the reduced-motion setting of the browser itself or of the operating system, not DevTools media emulation, which does not reach an SVG shown inside `<img>`.*
- **AC-56. Links and sections work.** On the branch page, signed out of GitHub: each of the four buttons opens its target of Appendix C and the target loads; each button can be reached with the Tab key, shows a focus ring and is announced by its label; each of the six repository links in the research section opens a public repository; each of the three links in the infrastructure section opens its page, which is a public repository for the first two and the merged pull request #3954 of `apache/iceberg-rust` for the third; the link in the writing section opens the writing page of `iam-amos.io`; and each of the two `<details>` elements is closed on load and opens and closes with a click and with the keyboard. *Test: manual; a note in the pull request listing the fourteen targets reached.*

### Withdrawn criteria

AC-1 to AC-27 are withdrawn (decision D-33). AC-28 and AC-29 were never used.

| Withdrawn | What it was | Successor |
|---|---|---|
| AC-1 | Header block | AC-30 |
| AC-2 | Header alt text | AC-31 |
| AC-3 | Line pin, later the inventory | AC-35, AC-36, AC-43 |
| AC-4 | Eight headings | AC-33 |
| AC-5 | 101 recorded facts of the earlier README | AC-35, with a new list |
| AC-6 | 28 link targets | AC-36, with eleven |
| AC-7 | Private repository | AC-37 |
| AC-8 | Images | AC-41 |
| AC-9 | Allowed HTML | AC-42 |
| AC-10 | Old images removed | AC-43 |
| AC-11 to AC-18 | Header image: size, safety, text, type, colour, motion, name, parity | AC-45 to AC-52, in that order |
| AC-19 | Light, dark and narrow | AC-54 |
| AC-20 | Typing and reduced motion | AC-55 |
| AC-21 | Headings render as headings | AC-54 |
| AC-22 | Typed commands | AC-53 |
| AC-23 | Command bar block | AC-32 |
| AC-24 | Button images | AC-44 |
| AC-25 | First-screen block | none; the block is not built |
| AC-26 | Collapsed sections | AC-34 |
| AC-27 | Buttons and sections work | AC-56 |

New with no predecessor: AC-38 (no contact details), AC-40 (earlier content removed), AC-57 (the clinical safety fix described by its outcome, issue #17), AC-58 (each infrastructure item states its limit, issue #19), AC-59 (the summary leads with AI systems engineering and keeps the predictions practice, issue #19), AC-60 (rows of the key and value block, issue #21), AC-61 (the Zealtech and the Examinations Council titles, issue #21) and AC-62 (the dissertation title, issue #21). AC-39 was defined and withdrawn on 2026-12-23 (decision D-35).

## Appendix A: the 20 text lines of the header

In document order. A double space in the source may separate columns; after collapsing white space each line reads as below.

| # | Line |
|---|---|
| 1 | `amos@nairobi: ~` |
| 2 | `$ whoami` |
| 3 | `Amos Bunde` |
| 4 | `AI Systems Engineer` |
| 5 | `Evals, ML Infrastructure and Reliability` |
| 6 | `role Head of Data and Applied AI` |
| 7 | `Inkomoko` |
| 8 | `location Nairobi, Kenya` |
| 9 | `experience 12 years building production` |
| 10 | `data and AI systems` |
| 11 | `education MSc Distinction, Liverpool` |
| 12 | `John Moores University` |
| 13 | `languages English, Swahili` |
| 14 | `$ cat mission.txt` |
| 15 | `I build AI systems and measure how they` |
| 16 | `fail. Predictions are written down before` |
| 17 | `any result, and the ones that failed are` |
| 18 | `reported as plainly as the ones that` |
| 19 | `held.` |
| 20 | `$` |

## Appendix B: alt text of the header image

One line, no line breaks, no double quotation mark, `<`, `>` or `&`:

```text
Terminal window. $ whoami: Amos Bunde. AI Systems Engineer · Evals, ML Infrastructure and Reliability. role: Head of Data and Applied AI, Inkomoko. location: Nairobi, Kenya. experience: 12 years building production data and AI systems. education: MSc Distinction, Liverpool John Moores University. languages: English, Swahili. $ cat mission.txt: I build AI systems and measure how they fail. Predictions are written down before any result, and the ones that failed are reported as plainly as the ones that held.
```

## Appendix C: the link bar

In this order (AC-32, AC-44). LABEL is the alt text, the `<title>` of both images and the text between the brackets. W is the `width` attribute in the README and the width of the view box.

| # | NAME | LABEL | Text drawn | W | `href` |
|---|---|---|---|---|---|
| 1 | `resume` | `resume.pdf` | `[ resume.pdf ]` | 134 | `https://github.com/AmosBunde/resume/blob/main/Amos_Bunde_Resume_ReciprocalResearch_ResearchScientist.pdf` |
| 2 | `site` | `iam-amos.io` | `[ iam-amos.io ]` | 142 | `https://iam-amos.io` |
| 3 | `linkedin` | `linkedin` | `[ linkedin ]` | 116 | `https://www.linkedin.com/in/amos-bunde` |
| 4 | `orcid` | `orcid` | `[ orcid ]` | 90 | `https://orcid.org/0009-0003-3419-5715` |

Image files: `assets/btn-NAME-dark.svg` and `assets/btn-NAME-light.svg`.

## Appendix D: headings and role openings

The seven heading lines, in order (AC-33). Each is two hash marks, one space and one code span, with nothing after the closing backtick.

```text
## `$ cat summary.txt`
## `$ ls ./research`
## `$ ls ./infrastructure`
## `$ cat experience.log`
## `$ cat stack.txt`
## `$ ls ./writing`
## `$ cat education.txt`
```

The seven role openings of the experience section, in order (AC-34). Each role line begins with one of them.

```text
**Head of Data and Applied AI, Inkomoko.** Aug 2026 – Present.
**Manager, Data Infrastructure, AIOps and Cloud Engineering, Aga Khan University.** Sep 2022 – Oct 2026.
**Senior Data Warehouse and Data Platform Manager, Copia Global.** Feb 2020 – Aug 2022.
**Data Engineering Lead (Contract), Zubale.** Sep 2020 – Aug 2021.
**Business Intelligence and Analytics Consultant, Zealtech Data Solutions.** May 2019 – Jan 2020.
**Data Analytics and Support Engineer, Cropnuts.** Jan 2018 – Apr 2019.
**Earlier, 2014–2017.**
```

## Appendix E: the resume fact inventory

121 strings, one per line (AC-35). Each occurs in `README.md` exactly as written here, including the en dashes in date ranges, the middle dots and the straight apostrophes. Each is taken from the resume of assumption A-20; where the resume sets a phrase across two columns or two lines, the string joins its parts in reading order (A-31, D-27). The exceptions are the strings of issue #19 (decisions D-41 and D-43), which are not in the resume: `AI Systems Engineer · Evals, ML Infrastructure and Reliability` (the title of the header, D-39), `I build AI systems and measure how they fail` and the string that begins `Predictions are written down` (the mission, D-39), `AI systems engineer with a statistics background`, `I work on evaluation, ML infrastructure and reliability`, `Each study begins with numbered predictions` and `its report gives the failed ones the same space as the supported ones` (the summary, D-42), `Manager, Data Infrastructure, AIOps and Cloud Engineering` (D-39), and the 19 strings from `Cold-Restore: platform recovery and topology benchmark` to `It covers the order of those two lists only`, which are taken from the pages of assumption A-35. Five strings are those of issue #21: `Head of Data and Applied AI, Inkomoko` is the owner's title of 2026-12-26 (decision D-47); `Nairobi, Kenya` is the location (decision D-45); and `Data Analytics and Support Engineer, Cropnuts`, `Assistant Research Officer, Redbric Consultancy` and `Health Information Systems Assistant, Ahero Sub-County Hospital (DHIS2/KHIS)` follow the owner's site and the general resume (decision D-46, assumption A-38), where the file of A-20 had them otherwise. Three more are those of the amendment to issue #21 and are the owner's word (decision D-49): `Business Intelligence and Analytics Consultant, Zealtech Data Solutions`, `Data Systems Analyst (Contract), Kenya National Examinations Council` and the string that begins `Dissertation (77%):`.

```text
Amos Bunde
AI Systems Engineer · Evals, ML Infrastructure and Reliability
Head of Data and Applied AI, Inkomoko
Nairobi, Kenya
12 years building production data and AI systems
MSc Distinction, Liverpool John Moores University
English, Swahili
I build AI systems and measure how they fail
Predictions are written down before any result, and the ones that failed are reported as plainly as the ones that held
AI systems engineer with a statistics background
I work on evaluation, ML infrastructure and reliability
Each study begins with numbered predictions
its report gives the failed ones the same space as the supported ones
What a persuasion score measures
3,939 ratings of 1,313 arguments on 75 claims
individual rater (90.6%)
reliability of 0.25
Nine predictions, two of them failed
Real-time against offline calcium imaging, scored on ground truth
Neurofinder recording with 330 labelled cells
79% of cells after a 20-second start and 99% by the end
agreeing at 0.97 with the offline result
Ten predictions: three supported, five mixed, two not supported
When the harness breaks the rule
1 in 41, against my prediction of at least 30%
from 71% to 38%
If an agent learns to game one grader, does it game another?
Of 108 PPO policies trained from scratch
gamed the unseen fourth in 20% of episodes
Ten predictions fixed in advance
Does error grow with distance from the training data, and the same way for every model?
up to 3.45 times for gradient boosting
0.93 times, interval 0.71 to 1.16
Stress tests for agent monitors
At a 1% alarm rate
Evaluation defects in public tools
EleutherAI's lm-evaluation-harness (issue #3930)
35 AfriXNLI task configurations across 18 languages
a 0.045 drop in standard accuracy showed as a 0.085 gain
Cold-Restore: platform recovery and topology benchmark
three-node k3s cluster
With 50 requests a second arriving
failed a median of 154 requests per deploy
exact in 30 of 30 restores
no acknowledged rows in 5 of 5 runs
Sixteen predictions fixed in advance: six supported, seven mixed, three not supported
one 8-core laptop
says nothing about scale
GPU fabric congestion simulator and router
A deterministic discrete-event simulator of GPU training fabrics in C++20
64-host Clos fabric, 4:1 oversubscribed, over 20 paired seeds
halved p99 flow-completion time against static ECMP (15.9 ms to 7.9 ms)
a tabular contextual bandit, did worse than both baselines
1024-host ring all-reduce of 2.1 million flows in 5.5 s on one core
The fabric is simulated, at packet-train granularity and not per packet
Stable order for view metadata in Apache Iceberg Rust
merged as pull request #3954
It covers the order of those two lists only
Aug 2026 – Present
lender operating in five countries
Data Strategy 2026–2029
one versioned file per source table
Manager, Data Infrastructure, AIOps and Cloud Engineering
Aga Khan University
Sep 2022 – Oct 2026
teams in Kenya and Pakistan
Promoted from senior engineer (2022) to lead (2023) to manager (2025)
reported to the Chief Data Officer
Afya Gemma, a MedGemma-based clinical decision support system
won a Google GenAI Accelerator Award
Reading 37 transcripts
recall@10 rose from 0.508 to 0.758 with the string fixed and to 0.824 with a normalised tokenizer
165 queries in 4 arms
7 production losses remained (3 at rerank, 2 at fusion, 2 at the retrievers)
a silent failure missed across four releases
from three to eight engineers across Kenya and Pakistan
NIH-funded Uzima-DS consortium (University of Michigan, KEMRI)
Senior Data Warehouse and Data Platform Manager, Copia Global
Feb 2020 – Aug 2022
cut referral programme payouts by 60%
about 250,000 transactions a day at 99.95% uptime
Data Engineering Lead (Contract), Zubale
Sep 2020 – Aug 2021
Kafka, Spark Structured Streaming and ClickHouse, cutting cost by about 25%
Business Intelligence and Analytics Consultant, Zealtech Data Solutions
May 2019 – Jan 2020
customer-360 data marts
Data Analytics and Support Engineer, Cropnuts
Jan 2018 – Apr 2019
soil data collection across Kenya, Senegal and Nigeria
Earlier, 2014–2017
Software Developer, SkyTOP Technologies
Data Systems Analyst (Contract), Kenya National Examinations Council
Assistant Research Officer, Redbric Consultancy
Health Information Systems Assistant, Ahero Sub-County Hospital (DHIS2/KHIS)
PPO (Stable-Baselines3)
exact, Clopper-Pearson, Wilson and cluster-bootstrap intervals
Suite2p, Neurofinder
Python, SQL, Bash; MPI, OpenMP, CUDA; Linux, Docker, Kubernetes, GitHub Actions; AWS, Google Cloud, Azure
12 published articles on AI evaluation and measurement
A paper on failure and recovery measured on a computing platform
MSc, Computing and Information Systems, Distinction
Liverpool John Moores University, Liverpool, United Kingdom, 2024 – 2026
Dissertation (77%): AI-Driven Workload and Energy Optimization for Exascale Scientific Computing
BSc, Applied Statistics with Computing
University of Kabianga, Kericho, Kenya, 2010 – 2014, conferred 2015
English (fluent), Swahili (native)
Stanford University, Agentic AI (Nov 2026)
Stanford University, Human-Centered Generative AI
MIT Professional Education, Data Leadership, AI, Cloud and Governance
Saïd Business School, University of Oxford, Leading AI Implementation
Udacity Nanodegree, Responsible AI
ISO 42001 AI management standards
Udacity Nanodegree, Machine Learning Model Optimization
BlueDot Impact (2025): Technical AI Safety
O'Reilly and Particular Software (2025)
HLRS, University of Stuttgart (2025)
Google Cloud (2025): AI Infrastructure series
Linux Foundation and Tetrate (2024–2025)
NVIDIA and Red Hat (2024)
Microsoft (2023): Certified: Azure Data Fundamentals
```

## Appendix F: the fourteen link targets

The complete set (AC-36). Targets 1 to 4 are the link bar, 5 to 10 the research section in order, 11 the writing section, and 12 to 14 the infrastructure section in order (issue #19; numbered last so that no earlier target changes its number).

```text
https://github.com/AmosBunde/resume/blob/main/Amos_Bunde_Resume_ReciprocalResearch_ResearchScientist.pdf
https://iam-amos.io
https://www.linkedin.com/in/amos-bunde
https://orcid.org/0009-0003-3419-5715
https://github.com/AmosBunde/Moved-Minds_what-a-persuasion-score-measures
https://github.com/AmosBunde/Live-Trace
https://github.com/AmosBunde/Phantom-Violation_agent-harness-artifact-attribution
https://github.com/AmosBunde/Reward-Gaming_RL-safety-environments
https://github.com/AmosBunde/Honest-Mistake_agent-monitor-stress-tests
https://github.com/AmosBunde/grounding-conditional-eval
https://iam-amos.io/writing/
https://github.com/AmosBunde/Cold-Restore_platform-recovery-topology-benchmark
https://github.com/AmosBunde/GPU-Fabric-Congestion-Simulator-Router
https://github.com/apache/iceberg-rust/pull/3954
```

## Appendix G: the text of `README.md`

The file as delivered, complete, from its first byte to its final newline. UTF-8, LF line endings. The automated criteria hold its structure, facts, links and exclusions; they do not pin every word, so the owner can later reword a sentence without a specification change as long as AC-30 to AC-43 and AC-57 to AC-59 still pass. The exceptions are the one item that AC-57 holds word for word, and the fifth role line, the "Earlier" line and the first item of the education section, which AC-61 and AC-62 hold word for word. In the header block of this text the title and the mission are those of issue #19, and the summary is the owner's paragraph of 2026-12-26 (decision D-43). The role and the location in the alt text, the title in the first role line and the three earlier job titles are those of issue #21 (decisions D-45 to D-47), and so are the Zealtech title, the Examinations Council entry and the dissertation title (decision D-49). The link bar block is as on `main` (decision D-44).

`````markdown
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
    <img src="assets/header-light.svg" alt="Terminal window. $ whoami: Amos Bunde. AI Systems Engineer · Evals, ML Infrastructure and Reliability. role: Head of Data and Applied AI, Inkomoko. location: Nairobi, Kenya. experience: 12 years building production data and AI systems. education: MSc Distinction, Liverpool John Moores University. languages: English, Swahili. $ cat mission.txt: I build AI systems and measure how they fail. Predictions are written down before any result, and the ones that failed are reported as plainly as the ones that held." width="400">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/AmosBunde/resume/blob/main/Amos_Bunde_Resume_ReciprocalResearch_ResearchScientist.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-resume-dark.svg"><img src="assets/btn-resume-light.svg" alt="resume.pdf" width="134"></picture></a>
  <a href="https://iam-amos.io"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-site-dark.svg"><img src="assets/btn-site-light.svg" alt="iam-amos.io" width="142"></picture></a>
  <a href="https://www.linkedin.com/in/amos-bunde"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg"><img src="assets/btn-linkedin-light.svg" alt="linkedin" width="116"></picture></a>
  <a href="https://orcid.org/0009-0003-3419-5715"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-orcid-dark.svg"><img src="assets/btn-orcid-light.svg" alt="orcid" width="90"></picture></a>
</p>

## `$ cat summary.txt`

AI systems engineer with a statistics background and 12 years building production data and AI systems. I work on evaluation, ML infrastructure and reliability. I built the evaluation harness and release gate for a clinical assistant that reached daily use by doctors, ran a platform behind about 250,000 transactions a day at 99.95% uptime, and have timed what deploys, failures and recovery cost on one host and on Kubernetes. I also study how agents, monitors and evaluation harnesses actually behave. Each study begins with numbered predictions, and its report gives the failed ones the same space as the supported ones.

## `$ ls ./research`

- **[What a persuasion score measures.](https://github.com/AmosBunde/Moved-Minds_what-a-persuasion-score-measures)** Took apart Anthropic's public persuasion dataset (3,939 ratings of 1,313 arguments on 75 claims) with a mixed model of the shift. Almost all of the variance was the individual rater (90.6%); single arguments had a reliability of 0.25. Nine predictions, two of them failed.
- **[Real-time against offline calcium imaging, scored on ground truth.](https://github.com/AmosBunde/Live-Trace)** Validated on a real Neurofinder recording with 330 labelled cells. Real-time processing found 79% of cells after a 20-second start and 99% by the end, with traces agreeing at 0.97 with the offline result. Ten predictions: three supported, five mixed, two not supported.
- **[When the harness breaks the rule.](https://github.com/AmosBunde/Phantom-Violation_agent-harness-artifact-attribution)** Injected one evaluation-harness defect at a time into an open-weight agent's episodes. Defects rarely created violations (1 in 41, against my prediction of at least 30%), but building the prompt without the chat template hid them, cutting the measured violation rate from 71% to 38%.
- **[If an agent learns to game one grader, does it game another?](https://github.com/AmosBunde/Reward-Gaming_RL-safety-environments)** Of 108 PPO policies trained from scratch, those trained on three exploit types gamed the unseen fourth in 20% of episodes; those trained without exploits never did. Ten predictions fixed in advance.
- **Does error grow with distance from the training data, and the same way for every model?** Placed every test item from three studies at its measured distance from training. Error rose with distance in every directly fitted predictor (up to 3.45 times for gradient boosting), while outputs constrained by a model of the problem, radiance-field depth and a mechanistic simulator, stayed near their in-distribution error (0.93 times, interval 0.71 to 1.16).
- **[Stress tests for agent monitors.](https://github.com/AmosBunde/Honest-Mistake_agent-monitor-stress-tests)** At a 1% alarm rate, monitors caught a minority of honest policy violations, and a new kind of violation at about chance.
- **[Evaluation defects in public tools.](https://github.com/AmosBunde/grounding-conditional-eval)** Diagnosed a defect in EleutherAI's lm-evaluation-harness (issue #3930) in which 35 AfriXNLI task configurations across 18 languages rendered one identical prompt for every document, and proposed the patch. GC-Accuracy, an open metric that credits honest abstention: a retrieval fix that read as a 0.045 drop in standard accuracy showed as a 0.085 gain.

## `$ ls ./infrastructure`

- **[Cold-Restore: platform recovery and topology benchmark.](https://github.com/AmosBunde/Cold-Restore_platform-recovery-topology-benchmark)** Ran a small market-data platform of three services on one host with Docker Compose and on a three-node k3s cluster with the same images, and timed every deploy, rollback, failure and database restore. With 50 requests a second arriving, replacing a single replica in place failed a median of 154 requests per deploy; two replicas behind a proxy, and k3s, failed none. Restoring PostgreSQL to a chosen second was exact in 30 of 30 restores, and when the database and its disk were lost, streaming the log lost no acknowledged rows in 5 of 5 runs. Sixteen predictions fixed in advance: six supported, seven mixed, three not supported. Everything ran on one 8-core laptop with small services, and the cluster's nodes were containers on it, so the study says nothing about scale.
- **[GPU fabric congestion simulator and router.](https://github.com/AmosBunde/GPU-Fabric-Congestion-Simulator-Router)** A deterministic discrete-event simulator of GPU training fabrics in C++20, with the routing policy behind one interface. On a simulated 64-host Clos fabric, 4:1 oversubscribed, over 20 paired seeds, congestion-aware flowlet routing halved p99 flow-completion time against static ECMP (15.9 ms to 7.9 ms), with the median unchanged. The learned router, a tabular contextual bandit, did worse than both baselines. The simulator reproduces the known incast throughput collapse and ran a 1024-host ring all-reduce of 2.1 million flows in 5.5 s on one core. The fabric is simulated, at packet-train granularity and not per packet; no real hardware was measured.
- **[Stable order for view metadata in Apache Iceberg Rust.](https://github.com/apache/iceberg-rust/pull/3954)** View metadata kept its schemas and versions in hash maps and wrote them in iteration order, so two writes of the same view could list them differently. The fix, merged as pull request #3954, writes both lists sorted by id, with a test over five schemas and five versions. It covers the order of those two lists only: the properties and each version's summary still follow hash map order.

## `$ cat experience.log`

**Head of Data and Applied AI, Inkomoko.** Aug 2026 – Present. Nairobi, Kenya · lender operating in five countries.

- Wrote the Data Strategy 2026–2029 with capability gates; set fairness principles and a human review route for lending analytics.
- Designed data contracts as one versioned file per source table, compiled to tests and locked in CI, with drift detection and quarantine so a failing load never reaches a decision.

**Manager, Data Infrastructure, AIOps and Cloud Engineering, Aga Khan University.** Sep 2022 – Oct 2026. Nairobi, Kenya · teams in Kenya and Pakistan. Promoted from senior engineer (2022) to lead (2023) to manager (2025); reported to the Chief Data Officer.

*Model evaluation and investigation*

- Built Afya Gemma, a MedGemma-based clinical decision support system grounded in national guidelines, with its evaluation harness and safety gates; it reached daily use by doctors and won a Google GenAI Accelerator Award.
- Reading 37 transcripts showed the accuracy metric was paying the model to guess, so a safer retrieval fix scored as a regression; this led to GC-Accuracy.
- Found that abbreviation expansion left parentheses attached to tokens: recall@10 rose from 0.508 to 0.758 with the string fixed and to 0.824 with a normalised tokenizer.
- Built a stage-attribution harness over 165 queries in 4 arms that assigns each loss to the retrievers, the fusion or the reranker; after a label audit, 7 production losses remained (3 at rerank, 2 at fusion, 2 at the retrievers).
- Identified and resolved a critical clinical AI safety defect, strengthened release controls and escalated residual risk through clinical governance; built a judge-free release gate that caught a silent failure missed across four releases.

*Leadership and platform*

- Grew the function from three to eight engineers across Kenya and Pakistan and developed two engineers into technical leads.
- Built the research and clinical data platform for the hospital and the NIH-funded Uzima-DS consortium (University of Michigan, KEMRI), with agreed service levels.

**Senior Data Warehouse and Data Platform Manager, Copia Global.** Feb 2020 – Aug 2022. Nairobi, Kenya · Kenya and Uganda.

- Shipped a recommendation API (LightGBM LambdaMART) that cut referral programme payouts by 60%; ran the platform behind about 250,000 transactions a day at 99.95% uptime.

**Data Engineering Lead (Contract), Zubale.** Sep 2020 – Aug 2021. Remote, Mexico.

- Re-architected the financial data platform on Kafka, Spark Structured Streaming and ClickHouse, cutting cost by about 25%; built and led a two-engineer team.

**Business Intelligence and Analytics Consultant, Zealtech Data Solutions.** May 2019 – Jan 2020. Nairobi, Kenya.

- Delivered dashboards, customer-360 data marts and machine learning models, and directed analytics operations.

**Data Analytics and Support Engineer, Cropnuts.** Jan 2018 – Apr 2019. Nairobi, Kenya.

- Built production chemometric calibration models for soil spectroscopy, supporting soil data collection across Kenya, Senegal and Nigeria.

**Earlier, 2014–2017.** Software Developer, SkyTOP Technologies; Data Systems Analyst (Contract), Kenya National Examinations Council; Assistant Research Officer, Redbric Consultancy; Health Information Systems Assistant, Ahero Sub-County Hospital (DHIS2/KHIS).

## `$ cat stack.txt`

| Area | Skills |
|---|---|
| **Experiments on AI systems** | Behavioural experiments on open-weight language models and agents, matched-episode designs, injected faults, held-out conditions; PyTorch, NumPy; PPO (Stable-Baselines3), custom environments with exact ground truth |
| **Statistics and design** | Pre-registered experiments; exact, Clopper-Pearson, Wilson and cluster-bootstrap intervals; mixed models and variance components; sequential tests with controlled false alarms; coverage checks by simulation against a known truth; seed-noise floors |
| **Neuroscience and modelling** | Calcium imaging simulation, motion correction and cell detection scored against ground truth (Suite2p, Neurofinder); radiance fields and structure from motion written from scratch; simulators calibrated on measurements |
| **Computing** | Python, SQL, Bash; MPI, OpenMP, CUDA; Linux, Docker, Kubernetes, GitHub Actions; AWS, Google Cloud, Azure |

## `$ ls ./writing`

- Full research reports with pre-registered plans, figures, intervals and limits for every study.
- 12 published articles on AI evaluation and measurement at [iam-amos.io](https://iam-amos.io/writing/).
- A paper on failure and recovery measured on a computing platform.

## `$ cat education.txt`

- **MSc, Computing and Information Systems, Distinction.** Liverpool John Moores University, Liverpool, United Kingdom, 2024 – 2026. Dissertation (77%): AI-Driven Workload and Energy Optimization for Exascale Scientific Computing.
- **BSc, Applied Statistics with Computing.** University of Kabianga, Kericho, Kenya, 2010 – 2014, conferred 2015.

Languages: English (fluent), Swahili (native).

<details>
<summary><b>Executive and professional education</b></summary>

- Stanford University, Agentic AI (Nov 2026): agentic system architecture, test-time compute scaling, self-improving AI methods, tool integration, memory systems engineering, multi-step reasoning, agent evaluation frameworks.
- Stanford University, Human-Centered Generative AI.
- MIT Professional Education, Data Leadership, AI, Cloud and Governance.
- Saïd Business School, University of Oxford, Leading AI Implementation.
- Udacity Nanodegree, Responsible AI: three courses (Generative AI Data Ethics, Data Governance for Generative AI, Generative AI Data Management) covering ISO 42001 AI management standards, AI risk assessment, AI governance framework design, AI regulatory compliance, algorithmic auditing, bias mitigation for generative AI, human-in-the-loop system design, AI incident management, synthetic data and RAG architecture.
- Udacity Nanodegree, Machine Learning Model Optimization: model deployment, LLM inference optimization, hardware-aware model optimization, deep learning model optimization, model evaluation, model profiling.

</details>

<details>
<summary><b>Courses and certifications</b></summary>

- BlueDot Impact (2025): Technical AI Safety.
- O'Reilly and Particular Software (2025): Reinforcement Learning with LLMs; Designing Distributed Systems; Distributed Systems Design Fundamentals.
- HLRS, University of Stuttgart (2025): Advanced Parallel Programming with MPI and OpenMP; GPU Programming Using CUDA; Unlocking HPC Performance with AMD Tools and GPUs.
- Google Cloud (2025): AI Infrastructure series: AI Hypercomputer, Cloud TPUs, Cloud GPUs.
- Linux Foundation and Tetrate (2024–2025): Kubernetes and Containers Fundamentals; Helm; Prometheus; Fluentd and Fluent Bit; Service Mesh; Istio Fundamentals.
- NVIDIA and Red Hat (2024): AI Infrastructure and Operations Fundamentals; Cloud-Native Development with OpenShift and Kubernetes.
- Microsoft (2023): Certified: Azure Data Fundamentals.

</details>
`````
