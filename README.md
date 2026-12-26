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

**Business Intelligence and Analytics Consultant (Contract), Zealtech Data Solutions.** May 2019 – Jan 2020. Nairobi, Kenya.

- Delivered dashboards, customer-360 data marts and machine learning models, and directed analytics operations.

**Data Analytics and Support Engineer, Cropnuts.** Jan 2018 – Apr 2019. Nairobi, Kenya.

- Built production chemometric calibration models for soil spectroscopy, supporting soil data collection across Kenya, Senegal and Nigeria.

**Earlier, 2014–2017.** Software Developer, SkyTOP Technologies; Data Systems Analyst, Kenya National Examinations Council; Assistant Research Officer, Redbric Consultancy; Health Information Systems Assistant, Ahero Sub-County Hospital (DHIS2/KHIS).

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

- **MSc, Computing and Information Systems, Distinction.** Liverpool John Moores University, Liverpool, United Kingdom, 2024 – 2026. Dissertation (77%): Reinforcement Learning and Bayesian Optimization for Workload Scheduling on HPC and Exascale Infrastructure.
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
