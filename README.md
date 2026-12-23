<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/terminal-dark.svg">
    <img src="assets/terminal-light.svg" alt="Terminal window. $ whoami: Amos Bunde. role: Head of Data and AI, Inkomoko. location: Nairobi, Kenya. focus: evaluation and measurement, with plans written before experiments. links: iam-amos.io, linkedin.com/in/amos-bunde, orcid.org/0009-0003-3419-5715. $ cat mission.txt: How wrong is a test set that sits next to its training data? Place every test item at its distance from the training data, then draw the curve. $ ls ./studies/: crop-maps, novel-view-3d, reward-gaming, eval-monitor, runtime-simulator, regenerated-benchmark, honest-abstention." width="720">
  </picture>
</p>

## `$ cat held-out-distance.md`

A model is usually scored on test data that sits next to its training data: neighbouring fields, neighbouring camera positions, workloads of the same size. Deployment asks for something further away. I went back to the per-item results of three of my studies, placed every test item at its actual distance from the training data, and drew the curve.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="analysis/held-out-distance/docs/img/distance-dark.svg">
  <img src="analysis/held-out-distance/docs/img/distance-light.svg" alt="Three panels. Crop maps, in macro-F1: the temporal CNN falls from 0.32 to 0.24 with distance and the forest on the raw series from 0.22 to 0.16, while the forest on growth-curve parameters stays near 0.16 throughout. Novel-view 3D: image error rises to 2.15 times its near-training value while depth error stays near 1.1 times. Runtime prediction: gradient boosting rises to 3.45 times and log-linear regression to 2.25 times, while the mechanistic simulator stays near 0.93 times." width="100%">
</picture>

<sub>Red and grey: fitted directly to the target. Blue: constrained by a model of the problem. Bands are 95% intervals from a cluster bootstrap. Small studies; the confounds are listed in the <a href="analysis/held-out-distance/">write-up, code and data</a>.</sub>

**Every predictor fitted directly to its target got worse with distance.** Two outputs did not: the depth inside a radiance field, and a simulator that adds up operator costs. I noticed that after the fact, so I turned it into a prediction that could fail and tested it where I had not looked.

**The test.** In the crop study I gave the same random forest two views of each field: the raw satellite time series, or 18 parameters of a fitted growth curve. The [plan and pass rules](https://github.com/AmosBunde/crop-map-spatial-validation/blob/main/FOLLOW_UP_PLAN.md) were committed before the run, and I wrote that I expected it to fail. It held: the structured model's error ratio from near to far was 1.02 against 1.08, difference −0.059 (95% interval −0.101 to −0.018).

**What it means, and does not.** The structured model is not the better classifier; it is worse beside the training data, and a neural network beats both everywhere. What the test shows is that everything the raw series adds is gained within a few hundred metres of a training field. Beyond 400 m the two forests score the same. Part of what a flexible model learns is the place it was trained in, and a distance curve shows how much.

I am Head of Data and AI at Inkomoko in Nairobi, with twelve years in data, machine learning and platform engineering. [Portfolio](https://iam-amos.io) | [LinkedIn](https://www.linkedin.com/in/amos-bunde) | [ORCID](https://orcid.org/0009-0003-3419-5715)

## `$ ls ./studies`

Each is small and complete: a plan written before the experiments ran, tests, committed result files, and a `REPORT.md` that says which predictions failed.

| Question | What I found | Built with |
|---|---|---|
| [How much does a random split overstate crop-map accuracy?](https://github.com/AmosBunde/crop-map-spatial-validation) | Macro-F1 fell from 0.29 to 0.21 when a whole image tile was held out instead of random fields (3,286 fields, Busia County, Kenya). [Interactive write-up](https://iam-amos.io/work/crop-map-spatial-validation/). | PyTorch, PostGIS, rasterio |
| [Does the usual held-out-view test flatter a 3D reconstruction?](https://github.com/AmosBunde/Novel-View_3D-reconstruction-evaluation) | Holding out a whole patch of viewing directions cost 1.9 dB of PSNR, while depth error rose only 3%. Radiance field and structure from motion written from scratch. | PyTorch, OpenCV |
| [If an agent learns to game one grader, does it game another?](https://github.com/AmosBunde/Reward-Gaming_RL-safety-environments) | Agents trained to game three exploit types gamed an unseen fourth in 20% of episodes. Agents trained without exploits never did. | PyTorch, PPO from scratch |
| Real regression, or a broken measurement? | A monitor for evaluations during training caught all 11 regressions of 5 points or more, with false alerts on 3 of 18 clean runs against 17 of 18 for a simple drop rule. | PyTorch, SciPy |
| [Can you predict a model's runtime without running it?](https://github.com/AmosBunde/Tensor-Workload_runtime-simulator) | A trace-driven simulator held about 20% error on workloads larger than any it was fitted on, where gradient boosting rose to 50%. Timing noise was high (30% repeat error) and is reported. | PyTorch, CPU only |
| [Can a regenerated benchmark still rank models?](https://github.com/AmosBunde/Procedural-Multimodal_benchmark-reliability-suite) | Nine open image-text and audio-text models on a benchmark generated from a seed. Regenerated test sets behaved like fresh samples, but 72 items per task fixed the top model only about half the time, and two of six image tasks could not rank any model. | PyTorch, open_clip |
| [Does standard accuracy punish honest abstention?](https://github.com/AmosBunde/grounding-conditional-eval) | One retrieval fix read as a 4.5-point regression under standard accuracy and an 8.5-point gain under GC-Accuracy. Technical report and open benchmark. | Python |

### `$ cat predictions-i-got-wrong.md`

I keep these in the reports, because a write-up with no failed predictions usually means the predictions were written afterwards.

- I expected a held-out viewpoint to damage geometry more than appearance. It was the reverse: 3% against 56%.
- I expected agents to keep gaming a grader after the exploit became more costly than the task. They stopped as soon as it did.
- I expected paired item-level tests to detect regressions earlier than unpaired ones. They did not, at matched false-alarm rates.
- I expected a simulator calibrated only on microbenchmarks to beat a regressor on an unseen thread count. It lost.

## `$ cat open-questions.md`

- Can a model be both structured and competitive beside its training data? The growth-curve forest kept a flat curve by discarding local signal; the harder goal is to keep the curve flat without the loss.
- Does the near-training part of an error-against-distance curve predict the far part, so the gap can be estimated before far data exists?
- In the 3D study the held-out views lost image quality but kept their geometry, and view-dependent colour explained only a tenth of the loss. What explains the rest?
- Agents that learned to game graders went straight for an unfamiliar object in 88% of episodes but succeeded in gaming with it only 20% of the time. Does the habit survive when honest work is also rewarded during training?
- A simulator calibrated on a busy machine was biased one way and on a quiet machine the other. How should a performance model carry the state of the machine it was calibrated on?

## `$ cat technical-skills.md`

| Area | Skills |
|---|---|
| **Evaluation engineering** | Gold sets and task suites, judge-free graders, LLM judges checked against human marks, CI release gates, sequential regression detection across checkpoints, eval-health checks, defect injection; Inspect AI, lm-evaluation-harness, Langfuse |
| **Statistics for evals** | Confidence and rank intervals, cluster bootstrap, paired exact tests, correction across repeated checks, recall at a fixed false-positive rate, item quality and label audits |
| **Models, RL and agents** | PyTorch, Hugging Face Transformers, PPO, CLIP, SigLIP and CLAP; open-weight models on vLLM and llama.cpp; LoRA fine-tuning with decontamination; LangGraph agents with tool allowlists and step budgets |
| **Retrieval** | Hybrid BM25 plus dense search, rank fusion, cross-encoder reranking, filtered vector search; pgvector, Qdrant, FAISS, LanceDB, Elasticsearch |
| **Performance** | Inference optimisation (KV caching, INT8 and INT4 quantisation, pruning), latency profiling and p95/p99 budgets, runtime prediction from operator traces; MPI, OpenMP, CUDA |
| **Data platforms** | Kafka, Spark Structured Streaming, Flink, Airflow, dbt, change data capture; Databricks, Delta Lake, Iceberg, PostgreSQL and PostGIS, ClickHouse, BigQuery, Redshift |
| **Infrastructure** | Terraform, Kubernetes, k3s, Helm, Docker, GitHub Actions; AWS, Azure, Google Cloud; Prometheus, Grafana, OpenTelemetry |
| **Languages** | Python, SQL, Bash, C++, TypeScript |

## `$ ls ./background`

<details>
<summary><b>Production systems I have led</b></summary>

- **Afya Gemma.** Clinical decision support grounded in Kenyan Ministry of Health guidelines, built at Aga Khan University Hospital and used by resident and intern doctors. Two-stage retrieval, release-blocking evaluation in CI, and deterministic safety gates for dosing content. Google GenAI Accelerator Award. The evaluation method is public in [grounding-conditional-eval](https://github.com/AmosBunde/grounding-conditional-eval).
- **Research and clinical data platform, Aga Khan University.** Lakehouse, streaming and governance across Kenya and Pakistan, including a real-time wearable stream from 615 health care workers for an NIH-funded consortium.
- **Commercial data platform, Copia Global.** About 250,000 transactions a day at 99.95% uptime, and a learning-to-rank model behind a live API that cut referral payouts by 60%.

Case studies with architecture diagrams are on [iam-amos.io/projects](https://iam-amos.io/projects/).

</details>

<details>
<summary><b>Open source</b></summary>

- **EleutherAI/lm-evaluation-harness.** Diagnosed a silent defect that left 35 AfriXNLI task configurations in 18 African languages scoring one identical prompt: the format strings passed through the template engine unrendered, with no error and plausible scores. I showed it with prompt hashes (200 documents produced 1 distinct prompt) and proposed a patch. [Issue #3930](https://github.com/EleutherAI/lm-evaluation-harness/issues/3930), [proposed patch #3932](https://github.com/EleutherAI/lm-evaluation-harness/pull/3932) (closed without merge).
- **[Agent-Arena](https://github.com/AmosBunde/Agent-Arena).** An evaluation platform for LLM agents: cost per correct answer as the headline metric and deterministic replay of traces.
- **[corpus-gate](https://github.com/AmosBunde/corpus-gate)** and **[anomaly-desk](https://github.com/AmosBunde/anomaly-desk).** Two builds in progress on one rule: nothing deploys without passing its evaluation suite.

</details>

<details>
<summary><b>Writing</b></summary>

- [Your Eval Harness Is Optimizing a Number That Hides the Thing You Care About](https://www.linkedin.com/pulse/your-eval-harness-optimizing-number-hides-thing-you-care-amos-b--3ourf/)
- [Our Clinical RAG Evaluation Was Rewarding the Wrong Behaviour](https://www.linkedin.com/pulse/our-clinical-rag-evaluation-rewarding-wrong-behaviour-amos-b--kkv7f/)
- [Static vs Dynamic Quantization: What Actually Breaks, and When](https://www.linkedin.com/pulse/static-dynamic-quantization-what-actually-breaks-when-amos-b--w6qsf/)

More on [iam-amos.io/writing](https://iam-amos.io/writing/).

</details>

<details>
<summary><b>Learning log: what I studied and what I made with it</b></summary>

What I studied, and what I made with it.

| When | What | What came out of it |
|---|---|---|
| Nov 2026 | 3D vision, reinforcement learning, performance modelling | The four newest studies above |
| 2026 | Earth observation and spatial statistics, self-taught | The crop-map study, including recovering coordinates for a dataset published without them |
| 2026 | MSc in Computing and Information Systems, Liverpool John Moores University | Dissertation: AI-Driven Workload and Energy Optimization for Exascale Scientific Computing |
| 2026 | Udacity Nanodegree, Machine Learning Model Optimization | [UdaciMed](https://github.com/AmosBunde/UdaciMed): a chest X-ray classifier with 87% fewer parameters, CPU latency from 33 ms to 0.5 ms, sensitivity held at 98.2% |
| 2026 | Udacity Nanodegree, Responsible AI | A gender-bias audit of a fine-tuned language model, and its repair |
| 2026 | Stanford University, Agentic AI; BlueDot Impact, Technical AI Safety | Shaped the reward-gaming and evaluation-monitoring studies |
| Earlier | HLRS Stuttgart: MPI, OpenMP and CUDA | The systems background behind the runtime simulator |

**In progress, no empirical results yet:** [non-separable-uq](https://github.com/AmosBunde/non-separable-uq), a calibration statistic for preference models across social contexts, and [ubuntu-rl](https://github.com/AmosBunde/ubuntu-rl), preference optimisation over a stakeholder graph.

</details>

## `$ cat how-i-work.md`

- The plan, the splits and the metrics are written down before the full run.
- Every number in a README comes from a committed result file.
- Failed predictions and noisy measurements go in the report, with the reason if I know it.
- One issue, one branch, one pull request.
