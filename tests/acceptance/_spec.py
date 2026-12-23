"""Values copied from docs/spec/01-prd.md (appendices A, B, D, E and A-1) and
docs/spec/05-design-brief.md (section "Palette"). They pin what the product must
contain. A change here is a specification change (PRD assumption A-10).
"""

# A-1: the baseline README.
BASELINE_COMMIT = "21d3b47a75705e93dcdf5d3831fc3184ef2b1d7e"
BASELINE_BLOB = "19290a18817dce61a3554023a29ff0ca2a5bba6c"
BASELINE_LINES = 124
BASELINE_BYTES = 13130

# Appendix A: the 18 text lines of the header, in document order.
HEADER_LINES = [
    'amos@nairobi: ~',
    '$ whoami',
    'Amos Bunde',
    'role Head of Data and AI, Inkomoko',
    'location Nairobi, Kenya',
    'focus evaluation and measurement, with plans',
    'written before experiments',
    'links iam-amos.io',
    'linkedin.com/in/amos-bunde',
    'orcid.org/0009-0003-3419-5715',
    '$ cat mission.txt',
    'How wrong is a test set that sits next to its training data?',
    'Place every test item at its distance from the training data,',
    'then draw the curve.',
    '$ ls ./studies/',
    'crop-maps/ novel-view-3d/ reward-gaming/ eval-monitor/',
    'runtime-simulator/ regenerated-benchmark/ honest-abstention/',
    '$',
]

# Appendix B: alt text of the header image.
HEADER_ALT = (
    'Terminal window. $ whoami: Amos Bunde. role: Head of Data and AI, '
    'Inkomoko. location: Nairobi, Kenya. focus: evaluation and measurement, '
    'with plans written before experiments. links: iam-amos.io, '
    'linkedin.com/in/amos-bunde, orcid.org/0009-0003-3419-5715. $ cat '
    'mission.txt: How wrong is a test set that sits next to its training '
    'data? Place every test item at its distance from the training data, '
    'then draw the curve. $ ls ./studies/: crop-maps, novel-view-3d, '
    'reward-gaming, eval-monitor, runtime-simulator, regenerated-benchmark, '
    'honest-abstention.'
)

# Appendix C, table "Headings": baseline line number, baseline text, new text.
HEADING_EDITS = [
    (23, "## The studies", "## `$ ls ./studies`"),
    (37, "### Predictions I got wrong", "### `$ cat predictions-i-got-wrong.md`"),
    (46, "## Open questions", "## `$ cat open-questions.md`"),
    (54, "## Technical skills", "## `$ cat technical-skills.md`"),
    (67, "## Background", "## `$ ls ./background`"),
    (119, "## How I work", "## `$ cat how-i-work.md`"),
]
# C-1: inserted before baseline line 6, followed by one empty line.
OPENING_HEADING = "## `$ cat held-out-distance.md`"

# AC-4: the seven heading lines of the new README, in order.
HEADINGS = [OPENING_HEADING] + [new for _, _, new in HEADING_EDITS]

# C-8: baseline line 32, first cell loses its link.
LINK_EDIT_LINE = 32
LINK_EDIT_OLD = (
    "[Real regression, or a broken measurement?]"
    "(https://github.com/AmosBunde/Eval-Fleet_training-run-monitor)"
)
LINK_EDIT_NEW = "Real regression, or a broken measurement?"

PRIVATE_REPO = "Eval-Fleet_training-run-monitor"

# Appendix D: the 101 recorded facts. The minus signs are U+2212.
RECORDED_FACTS = [
    '0.29 to 0.21',
    '3,286 fields',
    'Busia County, Kenya',
    '1.9 dB of PSNR',
    'depth error rose only 3%',
    '20% of episodes',
    'all 11 regressions of 5 points or more',
    '3 of 18 clean runs',
    '17 of 18',
    'about 20% error',
    'gradient boosting rose to 50%',
    '30% repeat error',
    'Nine open image-text and audio-text models',
    '72 items per task',
    'two of six image tasks',
    '4.5-point regression',
    '8.5-point gain',
    'GC-Accuracy',
    '1.02 against 1.08',
    'difference −0.059',
    '95% interval −0.101 to −0.018',
    '18 parameters of a fitted growth curve',
    'Beyond 400 m',
    'twelve years',
    '3% against 56%',
    '88% of episodes',
    'only 20% of the time',
    'only a tenth of the loss',
    '615 health care workers',
    'About 250,000 transactions a day',
    '99.95% uptime',
    'cut referral payouts by 60%',
    '35 AfriXNLI task configurations',
    '18 African languages',
    '200 documents produced 1 distinct prompt',
    'Issue #3930',
    'proposed patch #3932',
    'closed without merge',
    '87% fewer parameters',
    '33 ms to 0.5 ms',
    'sensitivity held at 98.2%',
    'Nov 2026',
    '0.32 to 0.24',
    '0.22 to 0.16',
    'near 0.16',
    '2.15 times',
    '1.1 times',
    '3.45 times',
    '2.25 times',
    '0.93 times',
    '95% intervals from a cluster bootstrap',
    '0009-0003-3419-5715',
    'Head of Data and AI at Inkomoko in Nairobi',
    'Afya Gemma',
    'Aga Khan University Hospital',
    'Kenyan Ministry of Health guidelines',
    'Google GenAI Accelerator Award',
    'Research and clinical data platform, Aga Khan University',
    'Kenya and Pakistan',
    'NIH-funded consortium',
    'Commercial data platform, Copia Global',
    'EleutherAI/lm-evaluation-harness',
    'Agent-Arena',
    'corpus-gate',
    'anomaly-desk',
    'grounding-conditional-eval',
    'UdaciMed',
    'MSc in Computing and Information Systems, Liverpool John Moores University',
    'AI-Driven Workload and Energy Optimization for Exascale Scientific Computing',
    'Udacity Nanodegree, Machine Learning Model Optimization',
    'Udacity Nanodegree, Responsible AI',
    'Stanford University, Agentic AI; BlueDot Impact, Technical AI Safety',
    'HLRS Stuttgart: MPI, OpenMP and CUDA',
    'non-separable-uq',
    'ubuntu-rl',
    'Your Eval Harness Is Optimizing a Number That Hides the Thing You Care About',
    'Our Clinical RAG Evaluation Was Rewarding the Wrong Behaviour',
    'Static vs Dynamic Quantization: What Actually Breaks, and When',
    'Evaluation engineering',
    'Statistics for evals',
    'Models, RL and agents',
    'Retrieval',
    'Performance',
    'Data platforms',
    'Infrastructure',
    'Languages',
    'Inspect AI, lm-evaluation-harness, Langfuse',
    'PyTorch, Hugging Face Transformers, PPO, CLIP, SigLIP and CLAP',
    'pgvector, Qdrant, FAISS, LanceDB, Elasticsearch',
    'MPI, OpenMP, CUDA',
    'Databricks, Delta Lake, Iceberg, PostgreSQL and PostGIS, ClickHouse, BigQuery, Redshift',
    'Terraform, Kubernetes, k3s, Helm, Docker, GitHub Actions; AWS, Azure, Google Cloud; Prometheus, Grafana, OpenTelemetry',
    'Python, SQL, Bash, C++, TypeScript',
    'Production systems I have led',
    'Open source',
    'Writing',
    'Learning log: what I studied and what I made with it',
    'The plan, the splits and the metrics are written down before the full run.',
    'Every number in a README comes from a committed result file.',
    'Failed predictions and noisy measurements go in the report, with the reason if I know it.',
    'One issue, one branch, one pull request.',
]

# Appendix E: the 25 link targets.
LINK_TARGETS = [
    'https://github.com/AmosBunde/crop-map-spatial-validation/blob/main/FOLLOW_UP_PLAN.md',
    'https://iam-amos.io',
    'https://www.linkedin.com/in/amos-bunde',
    'https://orcid.org/0009-0003-3419-5715',
    'https://github.com/AmosBunde/crop-map-spatial-validation',
    'https://iam-amos.io/work/crop-map-spatial-validation/',
    'https://github.com/AmosBunde/Novel-View_3D-reconstruction-evaluation',
    'https://github.com/AmosBunde/Reward-Gaming_RL-safety-environments',
    'https://github.com/AmosBunde/Tensor-Workload_runtime-simulator',
    'https://github.com/AmosBunde/Procedural-Multimodal_benchmark-reliability-suite',
    'https://github.com/AmosBunde/grounding-conditional-eval',
    'https://iam-amos.io/projects/',
    'https://github.com/EleutherAI/lm-evaluation-harness/issues/3930',
    'https://github.com/EleutherAI/lm-evaluation-harness/pull/3932',
    'https://github.com/AmosBunde/Agent-Arena',
    'https://github.com/AmosBunde/corpus-gate',
    'https://github.com/AmosBunde/anomaly-desk',
    'https://www.linkedin.com/pulse/your-eval-harness-optimizing-number-hides-thing-you-care-amos-b--3ourf/',
    'https://www.linkedin.com/pulse/our-clinical-rag-evaluation-rewarding-wrong-behaviour-amos-b--kkv7f/',
    'https://www.linkedin.com/pulse/static-dynamic-quantization-what-actually-breaks-when-amos-b--w6qsf/',
    'https://iam-amos.io/writing/',
    'https://github.com/AmosBunde/UdaciMed',
    'https://github.com/AmosBunde/non-separable-uq',
    'https://github.com/AmosBunde/ubuntu-rl',
    'analysis/held-out-distance/',
]

# 05-design-brief.md, "Palette": nine roles per theme.
PALETTES = {
    "dark": {
        "window": "#161B22",
        "bar": "#21262D",
        "border": "#30363D",
        "text": "#E6EDF3",
        "prompt": "#3FB950",
        "key": "#79C0FF",
        "muted": "#9198A1",
        "dot": "#8FA0B8",
        "patch": "#E8825F",
    },
    "light": {
        "window": "#F6F8FA",
        "bar": "#EAEEF2",
        "border": "#D0D7DE",
        "text": "#1F2328",
        "prompt": "#116329",
        "key": "#0550AE",
        "muted": "#57606A",
        "dot": "#1F2E43",
        "patch": "#BA3D1A",
    },
}
TEXT_ROLES = ("text", "prompt", "key", "muted")
MOTIF_ROLES = ("dot", "patch")

THEME_FILES = {
    "dark": "assets/terminal-dark.svg",
    "light": "assets/terminal-light.svg",
}
