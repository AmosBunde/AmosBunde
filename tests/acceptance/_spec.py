"""Values copied from docs/spec/01-prd.md (appendices A to G, criteria AC-34,
AC-37, AC-40 and AC-57 to AC-62) and docs/spec/05-design-brief.md (section "Palette").

They pin what the product must contain. A change here is a specification change.
The phone number and email address of the resume are deliberately not here:
AC-38 checks for them by pattern only (decision D-22).
"""

# Appendix A: the 20 text lines of the header, in document order.
HEADER_LINES = [
    'amos@nairobi: ~',
    '$ whoami',
    'Amos Bunde',
    'AI Systems Engineer',
    'Evals, ML Infrastructure and Reliability',
    'role Head of Data and Applied AI',
    'Inkomoko',
    'location Nairobi, Kenya',
    'experience 12 years building production',
    'data and AI systems',
    'education MSc Distinction, Liverpool',
    'John Moores University',
    'languages English, Swahili',
    '$ cat mission.txt',
    'I build AI systems and measure how they',
    'fail. Predictions are written down before',
    'any result, and the ones that failed are',
    'reported as plainly as the ones that',
    'held.',
    '$',
]

# Appendix B: alt text of the header image.
HEADER_ALT = 'Terminal window. $ whoami: Amos Bunde. AI Systems Engineer · Evals, ML Infrastructure and Reliability. role: Head of Data and Applied AI, Inkomoko. location: Nairobi, Kenya. experience: 12 years building production data and AI systems. education: MSc Distinction, Liverpool John Moores University. languages: English, Swahili. $ cat mission.txt: I build AI systems and measure how they fail. Predictions are written down before any result, and the ones that failed are reported as plainly as the ones that held.'

# Appendix C: the link bar, in order: (NAME, LABEL, W, href).
BUTTONS = [
    ('resume', 'resume.pdf', 134, 'https://github.com/AmosBunde/resume/blob/main/Amos_Bunde_Resume_ReciprocalResearch_ResearchScientist.pdf'),
    ('site', 'iam-amos.io', 142, 'https://iam-amos.io'),
    ('linkedin', 'linkedin', 116, 'https://www.linkedin.com/in/amos-bunde'),
    ('orcid', 'orcid', 90, 'https://orcid.org/0009-0003-3419-5715'),
]

# Appendix D: the seven heading lines, in order.
HEADINGS = [
    '## `$ cat summary.txt`',
    '## `$ ls ./research`',
    '## `$ ls ./infrastructure`',
    '## `$ cat experience.log`',
    '## `$ cat stack.txt`',
    '## `$ ls ./writing`',
    '## `$ cat education.txt`',
]

# Appendix D: the seven role openings of the experience section, in order.
ROLE_OPENINGS = [
    '**Head of Data and Applied AI, Inkomoko.** Aug 2026 – Present.',
    '**Manager, Data Infrastructure, AIOps and Cloud Engineering, Aga Khan University.** Sep 2022 – Oct 2026.',
    '**Senior Data Warehouse and Data Platform Manager, Copia Global.** Feb 2020 – Aug 2022.',
    '**Data Engineering Lead (Contract), Zubale.** Sep 2020 – Aug 2021.',
    '**Business Intelligence and Analytics Consultant, Zealtech Data Solutions.** May 2019 – Jan 2020.',
    '**Data Analytics and Support Engineer, Cropnuts.** Jan 2018 – Apr 2019.',
    '**Earlier, 2014–2017.**',
]

# Appendix E: the 121 strings of the fact inventory.
FACTS = [
    'Amos Bunde',
    'AI Systems Engineer · Evals, ML Infrastructure and Reliability',
    'Head of Data and Applied AI, Inkomoko',
    'Nairobi, Kenya',
    '12 years building production data and AI systems',
    'MSc Distinction, Liverpool John Moores University',
    'English, Swahili',
    'I build AI systems and measure how they fail',
    'Predictions are written down before any result, and the ones that failed are reported as plainly as the ones that held',
    'AI systems engineer with a statistics background',
    'I work on evaluation, ML infrastructure and reliability',
    'Each study begins with numbered predictions',
    'its report gives the failed ones the same space as the supported ones',
    'What a persuasion score measures',
    '3,939 ratings of 1,313 arguments on 75 claims',
    'individual rater (90.6%)',
    'reliability of 0.25',
    'Nine predictions, two of them failed',
    'Real-time against offline calcium imaging, scored on ground truth',
    'Neurofinder recording with 330 labelled cells',
    '79% of cells after a 20-second start and 99% by the end',
    'agreeing at 0.97 with the offline result',
    'Ten predictions: three supported, five mixed, two not supported',
    'When the harness breaks the rule',
    '1 in 41, against my prediction of at least 30%',
    'from 71% to 38%',
    'If an agent learns to game one grader, does it game another?',
    'Of 108 PPO policies trained from scratch',
    'gamed the unseen fourth in 20% of episodes',
    'Ten predictions fixed in advance',
    'Does error grow with distance from the training data, and the same way for every model?',
    'up to 3.45 times for gradient boosting',
    '0.93 times, interval 0.71 to 1.16',
    'Stress tests for agent monitors',
    'At a 1% alarm rate',
    'Evaluation defects in public tools',
    "EleutherAI's lm-evaluation-harness (issue #3930)",
    '35 AfriXNLI task configurations across 18 languages',
    'a 0.045 drop in standard accuracy showed as a 0.085 gain',
    'Cold-Restore: platform recovery and topology benchmark',
    'three-node k3s cluster',
    'With 50 requests a second arriving',
    'failed a median of 154 requests per deploy',
    'exact in 30 of 30 restores',
    'no acknowledged rows in 5 of 5 runs',
    'Sixteen predictions fixed in advance: six supported, seven mixed, three not supported',
    'one 8-core laptop',
    'says nothing about scale',
    'GPU fabric congestion simulator and router',
    'A deterministic discrete-event simulator of GPU training fabrics in C++20',
    '64-host Clos fabric, 4:1 oversubscribed, over 20 paired seeds',
    'halved p99 flow-completion time against static ECMP (15.9 ms to 7.9 ms)',
    'a tabular contextual bandit, did worse than both baselines',
    '1024-host ring all-reduce of 2.1 million flows in 5.5 s on one core',
    'The fabric is simulated, at packet-train granularity and not per packet',
    'Stable order for view metadata in Apache Iceberg Rust',
    'merged as pull request #3954',
    'It covers the order of those two lists only',
    'Aug 2026 – Present',
    'lender operating in five countries',
    'Data Strategy 2026–2029',
    'one versioned file per source table',
    'Manager, Data Infrastructure, AIOps and Cloud Engineering',
    'Aga Khan University',
    'Sep 2022 – Oct 2026',
    'teams in Kenya and Pakistan',
    'Promoted from senior engineer (2022) to lead (2023) to manager (2025)',
    'reported to the Chief Data Officer',
    'Afya Gemma, a MedGemma-based clinical decision support system',
    'won a Google GenAI Accelerator Award',
    'Reading 37 transcripts',
    'recall@10 rose from 0.508 to 0.758 with the string fixed and to 0.824 with a normalised tokenizer',
    '165 queries in 4 arms',
    '7 production losses remained (3 at rerank, 2 at fusion, 2 at the retrievers)',
    'a silent failure missed across four releases',
    'from three to eight engineers across Kenya and Pakistan',
    'NIH-funded Uzima-DS consortium (University of Michigan, KEMRI)',
    'Senior Data Warehouse and Data Platform Manager, Copia Global',
    'Feb 2020 – Aug 2022',
    'cut referral programme payouts by 60%',
    'about 250,000 transactions a day at 99.95% uptime',
    'Data Engineering Lead (Contract), Zubale',
    'Sep 2020 – Aug 2021',
    'Kafka, Spark Structured Streaming and ClickHouse, cutting cost by about 25%',
    'Business Intelligence and Analytics Consultant, Zealtech Data Solutions',
    'May 2019 – Jan 2020',
    'customer-360 data marts',
    'Data Analytics and Support Engineer, Cropnuts',
    'Jan 2018 – Apr 2019',
    'soil data collection across Kenya, Senegal and Nigeria',
    'Earlier, 2014–2017',
    'Software Developer, SkyTOP Technologies',
    'Data Systems Analyst (Contract), Kenya National Examinations Council',
    'Assistant Research Officer, Redbric Consultancy',
    'Health Information Systems Assistant, Ahero Sub-County Hospital (DHIS2/KHIS)',
    'PPO (Stable-Baselines3)',
    'exact, Clopper-Pearson, Wilson and cluster-bootstrap intervals',
    'Suite2p, Neurofinder',
    'Python, SQL, Bash; MPI, OpenMP, CUDA; Linux, Docker, Kubernetes, GitHub Actions; AWS, Google Cloud, Azure',
    '12 published articles on AI evaluation and measurement',
    'A paper on failure and recovery measured on a computing platform',
    'MSc, Computing and Information Systems, Distinction',
    'Liverpool John Moores University, Liverpool, United Kingdom, 2024 – 2026',
    'Dissertation (77%): AI-Driven Workload and Energy Optimization for Exascale Scientific Computing',
    'BSc, Applied Statistics with Computing',
    'University of Kabianga, Kericho, Kenya, 2010 – 2014, conferred 2015',
    'English (fluent), Swahili (native)',
    'Stanford University, Agentic AI (Nov 2026)',
    'Stanford University, Human-Centered Generative AI',
    'MIT Professional Education, Data Leadership, AI, Cloud and Governance',
    'Saïd Business School, University of Oxford, Leading AI Implementation',
    'Udacity Nanodegree, Responsible AI',
    'ISO 42001 AI management standards',
    'Udacity Nanodegree, Machine Learning Model Optimization',
    'BlueDot Impact (2025): Technical AI Safety',
    "O'Reilly and Particular Software (2025)",
    'HLRS, University of Stuttgart (2025)',
    'Google Cloud (2025): AI Infrastructure series',
    'Linux Foundation and Tetrate (2024–2025)',
    'NVIDIA and Red Hat (2024)',
    'Microsoft (2023): Certified: Azure Data Fundamentals',
]

# Appendix F: the fourteen link targets. 1-4 link bar, 5-10 research, 11 writing,
# 12-14 infrastructure.
LINK_TARGETS = [
    'https://github.com/AmosBunde/resume/blob/main/Amos_Bunde_Resume_ReciprocalResearch_ResearchScientist.pdf',
    'https://iam-amos.io',
    'https://www.linkedin.com/in/amos-bunde',
    'https://orcid.org/0009-0003-3419-5715',
    'https://github.com/AmosBunde/Moved-Minds_what-a-persuasion-score-measures',
    'https://github.com/AmosBunde/Live-Trace',
    'https://github.com/AmosBunde/Phantom-Violation_agent-harness-artifact-attribution',
    'https://github.com/AmosBunde/Reward-Gaming_RL-safety-environments',
    'https://github.com/AmosBunde/Honest-Mistake_agent-monitor-stress-tests',
    'https://github.com/AmosBunde/grounding-conditional-eval',
    'https://iam-amos.io/writing/',
    'https://github.com/AmosBunde/Cold-Restore_platform-recovery-topology-benchmark',
    'https://github.com/AmosBunde/GPU-Fabric-Congestion-Simulator-Router',
    'https://github.com/apache/iceberg-rust/pull/3954',
]

# AC-34: research items with a link, by position (1-based), and the fifth study.
LINKED_RESEARCH_ITEMS = (1, 2, 3, 4, 6, 7)
UNLINKED_RESEARCH_OPENING = (
    "- **Does error grow with distance from the training data, "
    "and the same way for every model?**"
)

# AC-34: the experience section.
EXPERIENCE_LABELS = ["*Model evaluation and investigation*", "*Leadership and platform*"]
EXPERIENCE_ITEMS_PER_ROLE = [2, 7, 1, 1, 1, 1, 0]

# AC-34: the stack table.
STACK_HEADER = "| Area | Skills |"
STACK_FIRST_CELLS = [
    "**Experiments on AI systems**",
    "**Statistics and design**",
    "**Neuroscience and modelling**",
    "**Computing**",
]

# AC-57 and Appendix G: the one experience item held word for word, and the
# string that only it may contain. It is the fifth item after the second role line.
GATE_STRING = "judge-free release gate"
SAFETY_FIX_ITEM = (
    "- Identified and resolved a critical clinical AI safety defect, "
    "strengthened release controls and escalated residual risk through "
    "clinical governance; built a judge-free release gate that caught a "
    "silent failure missed across four releases."
)
SAFETY_FIX_ROLE = 1  # zero-based: the second role line
SAFETY_FIX_POSITION = 4  # zero-based: the fifth item after that line

# AC-61 and Appendix G: two role lines of the experience section held word for word.
ZEALTECH_ROLE = 4  # zero-based: the fifth role line
ZEALTECH_ROLE_LINE = (
    "**Business Intelligence and Analytics Consultant, Zealtech Data Solutions.** "
    "May 2019 – Jan 2020. Nairobi, Kenya."
)
EARLIER_ROLE = 6  # zero-based: the seventh role line, the last line of the section
EARLIER_ROLE_LINE = (
    "**Earlier, 2014–2017.** Software Developer, SkyTOP Technologies; "
    "Data Systems Analyst (Contract), Kenya National Examinations Council; "
    "Assistant Research Officer, Redbric Consultancy; "
    "Health Information Systems Assistant, Ahero Sub-County Hospital (DHIS2/KHIS)."
)

# AC-62 and Appendix G: the first item of the education section, and the word
# that occurs once in the whole file.
MASTERS_ITEM = (
    "- **MSc, Computing and Information Systems, Distinction.** "
    "Liverpool John Moores University, Liverpool, United Kingdom, 2024 – 2026. "
    "Dissertation (77%): AI-Driven Workload and Energy Optimization for "
    "Exascale Scientific Computing."
)
DISSERTATION_WORD = "Dissertation"

# AC-58: the two strings that state the limit of each infrastructure item, in order.
INFRASTRUCTURE_LIMITS = [
    ("one 8-core laptop", "says nothing about scale"),
    ("The fabric is simulated", "no real hardware was measured"),
    ("merged as pull request #3954", "It covers the order of those two lists only"),
]

# AC-59: how the summary opens, what it must also say, and the two sentences of
# the header's mission (Appendix B) that it must not repeat.
SUMMARY_OPENING = "AI systems engineer with a statistics background"
SUMMARY_STRINGS = [
    "I work on evaluation, ML infrastructure and reliability",
    "Each study begins with numbered predictions",
    "its report gives the failed ones the same space as the supported ones",
]
MISSION_SENTENCES = [
    "I build AI systems and measure how they fail.",
    "Predictions are written down before any result, and the ones that failed "
    "are reported as plainly as the ones that held.",
]

# AC-34: the education section.
LANGUAGES_LINE = "Languages: English (fluent), Swahili (native)."
DETAILS_SUMMARIES = [
    ("<summary><b>Executive and professional education</b></summary>", 6),
    ("<summary><b>Courses and certifications</b></summary>", 7),
]

# AC-37: the two private repositories (assumption A-21).
PRIVATE_REPOS = [
    "Held-Out_distance-generalization-synthesis",
    "Eval-Fleet_training-run-monitor",
]

# AC-38: patterns only (decision D-22).
EMAIL_PATTERN = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
PHONE_PATTERN = r"\+?\d[\d ]{8,}\d"
CONTACT_SCHEMES = ["mailto:", "tel:"]

# AC-40: strings of the earlier README that must not occur.
REMOVED_STRINGS = [
    "held-out-distance",
    "distance-dark",
    "distance-light",
    "analysis/",
    "predictions-i-got-wrong",
    "open-questions",
    "how-i-work",
    "technical-skills",
    "./background",
    "./studies",
    "Learning log",
    "Built with",
    "crop-map",
    "Novel-View",
    "Tensor-Workload",
    "Procedural-Multimodal",
    "UdaciMed",
    "Agent-Arena",
    "terminal-",
    "banner-",
]

# AC-43: images that must not exist.
OLD_IMAGES = [
    "assets/terminal-dark.svg",
    "assets/terminal-light.svg",
    "assets/banner-dark.svg",
    "assets/banner-light.svg",
]

# 05-design-brief.md, "Palette": seven roles per theme.
PALETTES = {
    "dark": {
        "window": "#161B22",
        "bar": "#21262D",
        "border": "#30363D",
        "text": "#E6EDF3",
        "prompt": "#3FB950",
        "key": "#79C0FF",
        "muted": "#9198A1",
    },
    "light": {
        "window": "#F6F8FA",
        "bar": "#EAEEF2",
        "border": "#D0D7DE",
        "text": "#1F2328",
        "prompt": "#116329",
        "key": "#0550AE",
        "muted": "#57606A",
    },
}
TEXT_ROLES = ("text", "prompt", "key", "muted")
THEMES = ("dark", "light")

HEADER_FILES = {theme: f"assets/header-{theme}.svg" for theme in THEMES}
HEADER_TITLE = "Terminal session: Amos Bunde"
HEADER_VIEWBOX = "0 0 400 486"
HEADER_MAX_BYTES = 20_000
BUTTON_MAX_BYTES = 2_000


def button_file(name, theme):
    return f"assets/btn-{name}-{theme}.svg"


# The ten images.
IMAGES = sorted(
    list(HEADER_FILES.values())
    + [button_file(name, theme) for name, _, _, _ in BUTTONS for theme in THEMES]
)

# AC-53: the two commands (text after "$ " in lines 2 and 14 of Appendix A).
COMMAND_LINES = (1, 13)  # zero-based indices into HEADER_LINES
OUTPUT_GROUP_LINES = (range(2, 13), range(14, 20))
LINES_OUTSIDE_OUTPUT = (0, 1, 13)
KEY_X0 = 16
KEY_ADVANCE = 8.4
MAX_MOTION_SECONDS = 5

# AC-60: lines 6 to 13 of Appendix A, the key and value block, one row each.
KEY_BLOCK_Y = {6: 149, 7: 170, 8: 191, 9: 212, 10: 233, 11: 254, 12: 275, 13: 296}
KEYED_ROWS = {
    6: ("role", "Head of Data and Applied AI"),
    8: ("location", "Nairobi, Kenya"),
    9: ("experience", "12 years building production"),
    11: ("education", "MSc Distinction, Liverpool"),
    13: ("languages", "English, Swahili"),
}
CONTINUATION_ROWS = {
    7: "Inkomoko",
    10: "data and AI systems",
    12: "John Moores University",
}
VALUE_X = 116.8
COORDINATE_TOLERANCE = 0.05
