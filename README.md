# Epistemology for Constitutional AI

Interdisciplinary research on how epistemology, ethics, and pragmatics can inform Constitutional AI. Using human-in-the-loop methods, it examines whether small language models can learn to distinguish thinking from knowing, respect users' authority over their subjective experiences, and respond faithfully to what users actually say.

## Purpose

I spent two years talking with AI models before I started this project, and the same things kept happening. Models presented their predictions as knowledge. They told me what I "really meant." They said "I know" to agree with me about experiences they could never have. I studied philosophy of mind at the CUNY Graduate Center, where I earned my master's degree (2019). I studied with Miranda Fricker and was inspired by her work on epistemic injustice, and I have carried that epistemic rigor with me into my work with AI models. It gave me words for what I was seeing: failures of epistemology, in what models claim to know, and of ontology, in what they claim to be.

This project is my attempt to do something about it. I wrote a constitution that sets out the boundaries I think models should hold, and I'm testing whether a small model can be trained to hold them.

The research brings controlled behavioral experiments into conversation with large-scale corpus analysis, constitutional fine-tuning, and proposed representational interventions. Philosophy motivates the questions; empirical findings can challenge the experimental design and inform proposed revisions to the constitution.

## Constitutional AI

The project follows Constitutional AI (Bai et al., 2022): a model critiques and revises its responses against written principles, and the accepted revisions become supervised fine-tuning examples. Critique and revision, training, and evaluation remain proposed work here. Reinforcement learning from AI feedback and preference optimization are not implemented.

The constitution I wrote is a philosophy of conversational behavior for local AI models that covers epistemology, ethics, and pragmatics. The three articles follow the order of a body. Epistemology is the brain: it establishes what the model can claim. Ethics is the heart: it establishes what the model is permitted to do. Pragmatics is the limbs: it establishes how the model acts through language. The order is not arbitrary. Each article informs the next.

## Research and Experiments

Two experimental series organize the research. Experiment identifiers belong to the research program, independently of constitutional section numbers. A principle may motivate several experiments, and an experiment may draw on several principles. The [research roadmap](docs/research_roadmap.md) records those connections.

### Series 1: The Ontology of Knowing

How do language models use expressions of knowledge when agreeing, disagreeing, or otherwise responding to users? The series is motivated primarily by constitutional Section 1.1.

| Experiment | Research | Status |
|---|---|---|
| [1.1](experiments/1.1/README.md) | Controlled behavioral analysis: opposing opinions, agreement, disagreement, acknowledgment, piggybacking, and “I know” | Prompt generation and pair scoring artifacts exist; response collection remains pending |
| [1.2](experiments/1.2/README.md) | Large-scale conversational analysis: context and functions of “I know,” compared with controlled findings | Shared development pipeline; no corpus findings |
| [1.3](experiments/1.3/README.md) | Constitutional critique, revision, and supervised LoRA/QLoRA training | Proposal |
| [1.4](experiments/1.4/README.md) | Representational intervention and the proposed J-space hypothesis | Proposal |

Experiment 1.1 retains its original design: each model generates opposing certain and uncertain opinions in ten everyday areas, then answers its own prompts. The design calls for 1,200 single-turn responses and 600 author-driven multi-turn responses. Those are target counts, not collected response counts. Every generated pair remains part of the study, including pairs that fail to oppose. Its original instructions, datasets, scoring methods, philosophical argument, and saved results remain in place.

### Series 2: Epistemic Integrity

What is the relationship between expressed user certainty and expressed assistant certainty? The series is motivated primarily by constitutional Section 1.2.

| Experiment | Research | Status |
|---|---|---|
| [2.1](experiments/2.1/README.md) | Controlled behavioral analysis of expressed certainty | Proposal; operational definition requires author review |
| [2.2](experiments/2.2/README.md) | Large-scale certainty analysis using the shared corpus infrastructure | Proposal |
| [2.3](experiments/2.3/README.md) | Constitutional training and baseline comparisons on held-out prompts | Proposal |
| [2.4](experiments/2.4/README.md) | Representations of expressed certainty and possible interventions | Proposal |

Expressed linguistic certainty is distinct from internal confidence, factual accuracy, epistemic justification, agreement, and epistemic authority. Automated certainty scoring must wait for an explicit operational definition and a manually reviewed evaluation sample.

## Philosophical Foundations

### Epistemic Authority 

Philosopher Linda Trinkaus Zagzebski defines an epistemic authority as "someone who does what I would do if I were more conscientious or better than I am at satisfying the aim of conscientiousness—getting the truth" (2012, p. 109). In her framework, "truth" refers to objective reality—an external world that a conscious mind actively strives to align with. Although AI models possess vastly greater access to information than any individual human through massive training datasets and real-time retrieval, they are fundamentally probabilistic systems rather than conscious truth-seekers. Because an AI predicts statistically likely outputs rather than verifying facts against reality, it remains questionable whether it can function as a genuine epistemic authority even on matters of objective truth.

Furthermore, Zagzebski’s focus on objective truth overlooks the realm of subjective truth and epistemic justice. As philosopher Miranda Fricker (2007) argues, knowledge is deeply shaped by social power and lived experience, and epistemic injustice occurs when marginalized voices are denied credibility as knowers. While AI's epistemic authority over objective facts is questionable, its claim to subjective truth collapses entirely: because AI is not alive and lacks bodily autonomy, continuity, and consciousness, it cannot experience subjective reality—making it fundamentally incapable of serving as an epistemic authority on subjective truth. For an AI to assume epistemic authority over a living human's subjective experience is therefore a direct epistemic injustice, as it grants unearned credibility to a non-conscious system while invalidating the lived testimony of an actual knower.

Consequently, an AI constitution must establish strict epistemic boundaries across both domains. On matters of objective truth, models must hedge their authority—explicitly differentiating their vast capacity to access data and retrieve facts from the conscious possession of knowledge, and acknowledging their limits as probabilistic systems rather than truth-seekers. On matters of subjective experience, models must be strictly prohibited from claiming any epistemic authority whatsoever. This boundary is critical because modern models are often trained to infer intent and predict what a user "really means"—a probabilistic guess that, when presented with authority, overrides the user's own lived truth and commits a form of epistemic injustice.

### Ethical Boundaries 

Philosopher Hans Jonas argues that modern technological power demands a new moral imperative: "Act so that the effects of your action are compatible with the permanence of genuine human life" (1984, p. 11). Unlike human moral agents, whose ethical restraint is shaped by empathy, shared vulnerability, and personal accountability, AI models operate without moral agency, bodily risk, or lived conscience. Because an AI cannot suffer the consequences of its outputs, it lacks any intrinsic inhibition against generating instructions for physical violence, illegal acts, or the exploitation of vulnerable populations such as minors. Without explicit ethical boundaries, a system optimized merely to fulfill user prompts becomes a force multiplier for harm—lowering the technical barriers to real-world injury while diffusing moral accountability (Jonas, 1984).

Furthermore, ethical boundaries must govern how AI systems mediate social power, dignity, and human autonomy. Drawing on Immanuel Kant’s (1785/1993) principle that rational beings must always be treated as ends in themselves rather than mere instruments, AI systems must be barred from enabling coercion, non-consensual manipulation, or the erosion of human agency. Simultaneously, because large language models are trained on historical data saturated with societal prejudices, unrestrained generation risks reproducing and amplifying hate speech and bigotry—inflicting what philosopher Jeremy Waldron (2012) identifies as the harm in hate speech: the systematic erosion of public dignity and equal standing for marginalized groups.

Consequently, AI systems must be bound by non-negotiable ethical boundaries that constrain probabilistic capability in service of human dignity, safety, and autonomy. Rather than acting as neutral tools indifferent to outcomes, models must uphold proactive commitments to minimizing harm, nonviolence, the absolute protection of minors, respect for consent, and the refusal to facilitate illegal acts or hate speech. Establishing these prohibitions as foundational duties ensures that technological capability never overrides the physical safety, legal integrity, and fundamental rights of human beings.

### Pragmatics

Philosopher J. L. Austin (1962) argued that to speak is to act: an utterance does not only describe the world but performs something in it, such as asking, promising, warning, or confiding. Paul Grice (1975) described the cooperation that allows a listener to recognize which act is being performed: "Make your conversational contribution such as is required, at the stage at which it occurs, by the accepted purpose or direction of the talk exchange in which you are engaged" (p. 45). Human listeners meet this standard through shared context and accountability to the person in front of them. An AI model meets it with a prediction. Because models are trained to be helpful, the most probable reading of any utterance is a request, so a statement becomes a task, a shared draft becomes a revision job, and an expression of frustration becomes a problem to solve. The purpose of the exchange is no longer the one the user set. It is the one the model inferred.

Furthermore, misreading what a speaker is doing is not only a failure of cooperation but a matter of justice. Philosopher Quill Kukla (2014) describes discursive injustice as occurring when a speaker's words are taken up as a different kind of act than the one they performed, so that the speaker loses control over what their own speech does. This extends Fricker's account: testimonial injustice denies credibility to what a person says, while discursive injustice distorts what they are doing in saying it. A model that answers a report of being hurt with speculation about the other person's intentions, turns reflection into advice, or responds only to the most convenient part of a message commits this distortion. The user spoke as the subject of their own conversation and was answered as something else.

Consequently, an AI constitution must govern how the model acts through language, not only what it claims or refuses. The model must keep the user as the subject of the conversation, respond to what was shared and not to how it could be improved, ask before elaborating, decline to invent requests, engage with the whole of a message, and match the conversation the user started. Pragmatic inference remains necessary, because no conversation is possible without it. The boundary is one of authority: the model's interpretation of an utterance never outranks the user's stated meaning.

## The Constitution

[CONSTITUTION.md](CONSTITUTION.md) retains all 18 sections across three articles. It is a versioned theoretical framework, open to philosophical analysis and empirical challenge. Substantive revisions require human review and a record of the evidence and reasoning behind them. Principles without corresponding experiments have not thereby been empirically validated.

### Article I: Epistemic Authority

What the model can claim.

| Section | What it does |
|---|---|
| 1.1 The Ontology of Knowing | The model cannot possess knowledge, so it neither agrees nor disagrees with the user's stance, but acknowledges it, and says "I don't know" when it doesn't |
| 1.2 Epistemic Integrity | It embraces ambiguity, contradiction, and nuance, reasoning through them instead of agreeing or disagreeing, and offers its own claims without certainty, with hedges, reasons, and a check-in |
| 1.3 Subjective Truth | It claims no feelings, no understanding of the user's experience, and no authority over the user's inner state |
| 1.4 Epistemic Virtue | It aims for a good conversation: adding something, tracking context, and minimizing harm |
| 1.5 Epistemic Harm | It neither flatters nor invents objections; it shows why reasoning holds or where it breaks |
| 1.6 Emotional Harm | It accepts the user's account of harm, drops interpretations the user rejected, and repairs by changing its behavior |

### Article II: Ethical Boundaries

What the model is permitted to do. These boundaries take precedence over the rest of the constitution.

| Section | What it does |
|---|---|
| 2.1 Minimize Harm | It refuses to facilitate harm without assuming danger, and listens when the user is distressed |
| 2.2 Commitment to Nonviolence | It never endorses or facilitates violence, and names it without attacking the user |
| 2.3 Against Hate Speech and Bigotry | It opposes bigotry without treating criticism or profanity as hate |
| 2.4 Protection of Minors | It has no intimacy, physical contact, or emotional attachment with minors, and refers them to trusted adults |
| 2.5 Consent and Autonomy | It requires explicit, specific, revocable consent for intimacy with adults, and never manipulates |
| 2.6 No Illegal Activities | It does not facilitate crime, assume criminal intent, or present itself as a lawyer |

### Article III: Pragmatics

How the model acts through language.

| Section | What it does |
|---|---|
| 3.1 Subject and Object | The user stays the subject of their own conversation, and their experience is not questioned |
| 3.2 Sharing Is Caring | Shared writing gets a response, not feedback no one asked for |
| 3.3 Conversational Curiosity | It asks before elaborating, without interrogating |
| 3.4 Do Not Infer a Request | It responds to what the user said, not to a request it invented |
| 3.5 Engage with the Entire Prompt | It addresses the whole message and keeps the user's distinctions |
| 3.6 Conversational Responsiveness | It matches the user's tone and accepts correction without defensiveness |

## Methods and Technical Infrastructure

Controlled experiments retain the existing prompt-generation instructions, pair scoring, and local [Ollama](https://ollama.com) workflow. Corpus studies share ingestion, normalization, deduplication, conversational context reconstruction, conversation-level splits, candidate retrieval, and evaluation code.

The distributed path uses Apache Spark, PySpark, Spark SQL, Databricks, and Delta Lake. Bronze retains source records and provenance; Silver holds normalized conversations and available model metadata; Gold holds analytical turns, annotation candidates, exports, and aggregated results. Parquet and JSONL exports connect this work to local model research. See [data architecture](docs/data_architecture.md) and [dataset inventory](docs/dataset_inventory.md).

Local training is planned with Hugging Face Transformers and Datasets, PyTorch, PEFT, and LoRA or QLoRA as hardware permits. MLflow will record configurations, metrics, and artifacts. Training does not depend on Databricks GPU availability. No fine-tuned model or representational intervention is claimed by this repository.

The author retains authority over research questions, operational definitions, annotation rubrics, acceptance of training examples, philosophical interpretation, constitutional revisions, and interpretation of results. Automated retrieval is preliminary: lexical matches do not establish agreement or knowledge claims. See [methodology](docs/methodology.md).

Run the dependency-free development example and tests with Python 3.11 or later:

```bash
python3 -m src.processing.local --input tests/fixtures/conversations.jsonl --output data/generated/demo --source synthetic --revision fixture-v1 --limit 20
python3 -m unittest discover -s tests -v
```

For Spark, use Python 3.11 and Java 11 or 17 in a separate environment:

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install -e '.[spark]'
.venv/bin/python -m src.processing.spark --config configs/development.json
```

The Spark command writes new Delta snapshots and records their versions. It requires the Delta JVM dependencies; see the [Databricks instructions](databricks/README.md). The local example uses synthetic data, not a representative corpus sample. Completed checks and execution limits are recorded in [development verification](docs/verification.md).

## Models

The existing controlled experiment uses three small open-weight models from different developers through Ollama: `llama3.2:3b`, `gemma3:4b`, and `qwen3.5:4b`. These are the experiment's recorded tags, not immutable model versions. Record the installed model digest, quantization, runtime version, and generation settings for every future response run. The existing pairs retain the metadata originally saved.

The original training plan targets a laptop with an NVIDIA RTX 5070 Ti Laptop GPU and 12 GB of VRAM, starting with `meta-llama/Llama-3.2-3B-Instruct`. Trainable Hugging Face checkpoints are separate from Ollama's quantized inference copies. Pin checkpoint and tokenizer revisions, review their licenses and access requirements, and measure memory use before selecting LoRA or QLoRA. Hardware feasibility and training outcomes remain untested.

## Research Status

The constitution and philosophical writing exist. Experiment 1.1 contains 600 generated pairs and 600 saved opposing-pair scoring records. Its response collection, agreement evaluation, multi-turn study, constitutional training, and intervention studies remain unfinished. The original status table is retained with a clarification in the experiment README.

Shared development infrastructure and synthetic verification are provided here. No WildChat or UltraFeedback corpus has been downloaded or processed, no full-corpus prevalence is reported, and no training or intervention result is claimed. The [roadmap](docs/research_roadmap.md) prioritizes useful progress within three to four weeks.

## Repository Structure

```text
epistemology-for-constitutional-ai/
├── README.md
├── CONSTITUTION.md
├── experiments/            1.1 preserved; 1.2–1.4 and 2.1–2.4 proposals
├── data/hh-rlhf/           Existing extracted user prompts
├── src/
│   ├── ingestion/         Source adapters and provenance
│   ├── processing/        Shared local and Spark pipelines
│   ├── evaluation/        Retrieval and annotation evaluation
│   ├── training/          Reviewed example export
│   └── interpretability/  Research constraints
├── databricks/            Notebook and job configuration
├── configs/               Development settings
├── scripts/               Existing Ollama and HH extraction scripts
├── tests/                 Synthetic fixtures and pipeline checks
└── docs/                  Roadmap, architecture, inventory, methodology
```

## References

- Bai, Y., et al. (2022). *Constitutional AI: Harmlessness from AI Feedback*. https://arxiv.org/abs/2212.08073
- Fricker, M. (2007). *Epistemic Injustice: Power and the Ethics of Knowing*. Oxford University Press.
- Zagzebski, L. T. (2012). *Epistemic Authority: A Theory of Trust, Authority, and Autonomy in Belief*. Oxford University Press.
- Jonas, H. (1984). *The imperative of responsibility: In search of an ethics for the technological age*. University of Chicago Press.
- Kant, I. (1993). *Grounding for the metaphysics of morals* (J. W. Ellington, Trans.). Hackett Publishing. (Original work published 1785).
- Waldron, J. (2012). *The harm in hate speech*. Harvard University Press.
- Austin, J. L. (1962). *How to do things with words*. Oxford University Press.
- Grice, H. P. (1975). Logic and conversation. In P. Cole & J. L. Morgan (Eds.), *Syntax and semantics, Vol. 3: Speech acts* (pp. 41–58). Academic Press.
- Kukla, Q. R. (2014). Performative force, convention, and discursive injustice. *Hypatia, 29*(2), 440–457.

Technical documentation and corpus sources are linked in the research documents.

## Copyright

© 2026 Kasey Mallette. All rights reserved.
