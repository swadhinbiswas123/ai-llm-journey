# AI & LLM Engineer — Full-Proof Learning Roadmap (Job-Friendly + Future-Secure)

## Goal

There are several career paths in the AI/LLM field:

| Role | What they do |
|---|---|
| AI Application Engineer | Build products on top of existing AI models/APIs |
| LLM Engineer | LLM integration, RAG, agents, fine-tuning, evaluation and serving |
| Machine Learning Engineer | Train and deploy ML models |
| Deep Learning Engineer | Build neural networks and deep learning systems |
| AI Researcher | Research new models/algorithms |
| AI Infrastructure Engineer | Optimize GPUs, distributed training and inference |

**My path:** Leverage my existing JavaScript, React, Node.js and backend experience to become a job-ready **AI Application Engineer** first (Stages 1–3, ~12 weeks). Then build deep, future-proof **LLM Engineer** skills through math, machine learning, deep learning, transformers and fine-tuning (Stages 4–5).

Core principles of this roadmap:
- **Job-ready core first, deep foundation second** — get real AI engineering skills fast, enough to start working in remote roles or client workflows.
- **A reliable engineer, not a wrapper developer** — evals, cost/latency and security are what separate engineers from tutorial-learners.
- **Career execution runs in parallel** — proof of work and outreach start right after Stage 2.

The long-term goal is an AI-powered SaaS (AI Business Growth Advisor), so starting with product engineering and moving gradually into model engineering is the most practical progression.

---

## 1. Overall Roadmap

```text
Stage 1: Python & Backend-Ready Foundation          (Weeks 1–3)
  ↓
Stage 2: Applied LLM Engineering, Agents & RAG      (Weeks 4–9)    ← First job-ready core
  ↓
Stage 3: Evaluation, Cost/Latency & Reliability     (Weeks 10–12)  ← Hiring differentiator
  ↓
Stage 4: Math, Classical ML, NLP & Deep Learning    (Weeks 13–22)  ← Deep future-proof base
  ↓
Stage 5: Transformers, Fine-Tuning & Model Serving  (Weeks 23–32)  ← Senior/LLM Engineer depth
  ↓
Advanced Specialization

Stage 6: Job & Career Execution — continuous from Stage 2 onwards (parallel track)
```

---

## 2. Stage-by-Stage Learning Plan

> Every topic has free resources next to it. Start with the first link; the others are alternatives or go deeper. All links are free (some sites may require a free account).

### Stage 1 — Python & Backend-Ready Foundation (Weeks 1–3)

With a backend/JS background, Python syntax and OOP come quickly. The real goal of this stage is building **production coding habits**, not just learning syntax.

**Main courses:** [CS50 Python](https://cs50.harvard.edu/python/) · [Official Python Tutorial](https://docs.python.org/3/tutorial/) · [Exercism Python (practice)](https://exercism.org/tracks/python)

**Python Core**

| Topic | Free resources |
|---|---|
| Variables, data types, strings | [Python Tutorial: Introduction](https://docs.python.org/3/tutorial/introduction.html) |
| Lists, tuples, sets, dictionaries, comprehensions | [Python Tutorial: Data Structures](https://docs.python.org/3/tutorial/datastructures.html) |
| Conditions, loops, functions | [Python Tutorial: Control Flow](https://docs.python.org/3/tutorial/controlflow.html) |
| OOP, classes | [Python Tutorial: Classes](https://docs.python.org/3/tutorial/classes.html) · [Real Python: OOP](https://realpython.com/python3-object-oriented-programming/) |
| Modules, packages | [Python Tutorial: Modules](https://docs.python.org/3/tutorial/modules.html) |
| Exceptions | [Python Tutorial: Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html) |
| File handling, JSON | [Python Tutorial: Input and Output](https://docs.python.org/3/tutorial/inputoutput.html) |
| Iterators, generators | [Real Python: Generators](https://realpython.com/introduction-to-python-generators/) |
| Type hints | [mypy Type Hints Cheat Sheet](https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html) · [typing docs](https://docs.python.org/3/library/typing.html) |
| async/await (essential for LLM API calls & concurrent requests) | [Real Python: Async IO](https://realpython.com/async-io-python/) · [asyncio docs](https://docs.python.org/3/library/asyncio.html) |
| HTTP requests and APIs | [HTTPX docs (sync + async)](https://www.python-httpx.org/) · [Requests Quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/) |

**Practice:** [Week 1 test-driven exercises](https://github.com/swadhinbiswas123/ai-llm-journey/tree/master/exercises/week1) · [Exercism Python (topic-wise, with tests + free mentoring)](https://exercism.org/tracks/python) · [CS50P problem sets](https://cs50.harvard.edu/python/) · [Codewars (8–6 kyu)](https://www.codewars.com/) · [Practice Python](https://www.practicepython.org/) · [futurecoder (if brand new)](https://futurecoder.io/) · [HackerRank Python](https://www.hackerrank.com/domains/python) · [Advent of Code](https://adventofcode.com/)

**Modern Python Workflow**

| Topic | Free resources |
|---|---|
| `uv` — environment & package management | [uv: Getting Started](https://docs.astral.sh/uv/getting-started/) · [uv: Projects guide](https://docs.astral.sh/uv/guides/projects/) |
| Pydantic — schema validation & typed models | [Pydantic: Models](https://docs.pydantic.dev/latest/concepts/models/) |
| Config / `.env` handling | [Pydantic Settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/) |
| FastAPI | [FastAPI Tutorial – User Guide](https://fastapi.tiangolo.com/tutorial/) |
| Git basics | [Pro Git book](https://git-scm.com/book/en/v2) · [Learn Git Branching (interactive)](https://learngitbranching.js.org/) |
| Docker basics | [Docker: Get Started](https://docs.docker.com/get-started/) · [FastAPI in Containers (Docker)](https://fastapi.tiangolo.com/deployment/docker/) |
| `src/` project structure | [Python Packaging: src layout vs flat layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/) |
| Basic tests (pytest) | [pytest: Get Started](https://docs.pytest.org/en/stable/getting-started.html) |
| Shell, Git, tooling overall | [MIT Missing Semester](https://missing.csail.mit.edu/) |

**Practice:** No drill site — practice by building: a small notes/TODO API with Pydantic models, `.env` settings and [FastAPI tests](https://fastapi.tiangolo.com/tutorial/testing/); then containerize it with Docker.

**Data & SQL Fundamentals**

| Topic | Free resources |
|---|---|
| SQL queries (SELECT, WHERE, ORDER BY) | [SQLBolt (interactive)](https://sqlbolt.com/) · [Kaggle: Intro to SQL](https://www.kaggle.com/learn/intro-to-sql) |
| JOIN, GROUP BY, aggregation | [PostgreSQL Tutorial (site)](https://www.postgresqltutorial.com/) · [Kaggle: Advanced SQL](https://www.kaggle.com/learn/advanced-sql) |
| How indexes work | [Use The Index, Luke](https://use-the-index-luke.com/) |
| PostgreSQL basics | [Official PostgreSQL Tutorial](https://www.postgresql.org/docs/current/tutorial.html) |
| NumPy arrays, shapes | [NumPy: Absolute Beginners](https://numpy.org/doc/stable/user/absolute_beginners.html) |
| Broadcasting | [NumPy: Broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html) |
| Pandas DataFrames, CSV/JSON | [10 Minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html) · [Kaggle: Pandas](https://www.kaggle.com/learn/pandas) |
| Missing values, data cleaning | [pandas: Missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html) · [Kaggle: Data Cleaning](https://www.kaggle.com/learn/data-cleaning) |
| Filtering, grouping, aggregation | [pandas: Group by](https://pandas.pydata.org/docs/user_guide/groupby.html) |
| Basic visualization | [Matplotlib Quick Start](https://matplotlib.org/stable/users/explain/quick_start.html) · [Kaggle: Data Visualization](https://www.kaggle.com/learn/data-visualization) |
| Avoiding data leakage | [Kaggle: Data Leakage](https://www.kaggle.com/code/alexisbcook/data-leakage) |

**Practice:** [SQLBolt exercises](https://sqlbolt.com/) · [PG Exercises (PostgreSQL)](https://pgexercises.com/) · [HackerRank SQL](https://www.hackerrank.com/domains/sql) · [Kaggle Pandas](https://www.kaggle.com/learn/pandas) & [Kaggle SQL](https://www.kaggle.com/learn/intro-to-sql) (exercise after every lesson) · [100 NumPy exercises](https://github.com/rougier/numpy-100) · [Pandas exercises](https://github.com/guipsamora/pandas_exercises)

**Milestone & Mini-Project:** A clean FastAPI service + data cleaning/summary script (read, clean, summarize and save a JSON/CSV business dataset). `src/` structure, Pydantic models, set up with `uv` — no messy notebook-only habits.

---

### Stage 2 — Applied LLM Engineering, Agents & RAG (Weeks 4–9) — First Job-Ready Core

This is where real AI engineering skills come fastest — enough to start working in remote roles or client workflows.

**Main courses:** [Anthropic Courses (GitHub)](https://github.com/anthropics/courses) · [Hugging Face Agents Course](https://huggingface.co/learn/agents-course) · [DeepLearning.AI Short Courses](https://www.deeplearning.ai/short-courses/)

**LLM Concepts Primer (just enough to use APIs well)**

| Topic | Free resources |
|---|---|
| What an LLM is and how it works (overview) | [Karpathy: Intro to LLMs (video)](https://www.youtube.com/watch?v=zjkBMFhNj_g) |
| Tokens | [Tiktokenizer (interactive)](https://tiktokenizer.vercel.app/) |
| Context window | [Claude Docs: Context windows](https://docs.claude.com/en/docs/build-with-claude/context-windows) |
| Chat templates & message roles | [HF: Chat templates](https://huggingface.co/docs/transformers/main/en/chat_templating) |
| Temperature, top-k, top-p | [HF Blog: How to generate text](https://huggingface.co/blog/how-to-generate) |
| Why hallucinations happen & how to reduce them | [Claude Docs: Reduce hallucinations](https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |
| Hosted vs open-weight; size vs cost/latency | [Artificial Analysis (model comparison)](https://artificialanalysis.ai/) · [HF Models](https://huggingface.co/models) |

**Practice:** Build a CLI that counts tokens in a prompt and estimates its cost for 2–3 models; try the same prompt at different temperatures and compare.

**LLM APIs, Structured Outputs & Tools**

| Topic | Free resources |
|---|---|
| Provider APIs and SDKs | [Claude Docs: Get started](https://docs.claude.com/en/docs/get-started) · [OpenAI Quickstart](https://platform.openai.com/docs/quickstart) · [Gemini API docs](https://ai.google.dev/gemini-api/docs) |
| Streaming responses | [Claude Docs: Streaming](https://docs.claude.com/en/docs/build-with-claude/streaming) · [OpenAI: Streaming](https://platform.openai.com/docs/guides/streaming-responses) |
| Prompt design | [Anthropic Prompt Engineering Interactive Tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial) · [Claude Docs: Prompt engineering](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview) · [Prompting Guide](https://www.promptingguide.ai/) |
| Structured outputs / strict JSON schema | [Instructor docs](https://python.useinstructor.com/) · [OpenAI: Structured Outputs](https://platform.openai.com/docs/guides/structured-outputs) |
| Tool/function calling | [Claude Docs: Tool use](https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview) · [OpenAI: Function calling](https://platform.openai.com/docs/guides/function-calling) |
| Conversation history & context management | [Anthropic: Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) |
| Retries, timeouts, rate limits, fallbacks | [Claude Docs: Rate limits](https://docs.claude.com/en/api/rate-limits) · [Tenacity (retry library)](https://tenacity.readthedocs.io/) · [LiteLLM: Fallbacks/Routing](https://docs.litellm.ai/) |
| MCP (Model Context Protocol) | [MCP: Introduction](https://modelcontextprotocol.io/) · [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) |

**Practice:** [Anthropic Prompt Engineering Interactive Tutorial (exercises in every chapter)](https://github.com/anthropics/prompt-eng-interactive-tutorial) · [Claude Cookbooks (run, then modify the notebooks)](https://github.com/anthropics/claude-cookbooks) · Build: a structured-output extractor (text → validated Pydantic model) with retries and a fallback model.

**Stateful Agents & Workflows**

| Topic | Free resources |
|---|---|
| When to use an agent vs a simple workflow | [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) |
| Multi-step agent logic (LangGraph) | [LangChain Academy: Intro to LangGraph (free course)](https://academy.langchain.com/courses/intro-to-langgraph) · [LangGraph docs](https://langchain-ai.github.io/langgraph/) |
| Multi-step agent logic (PydanticAI) | [PydanticAI docs](https://ai.pydantic.dev/) |
| State management, persistence | [LangGraph: Persistence](https://langchain-ai.github.io/langgraph/concepts/persistence/) |
| Error recovery | [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) · [HF Agents Course](https://huggingface.co/learn/agents-course) |
| Human-in-the-Loop approval flow | [LangGraph: Human-in-the-loop](https://langchain-ai.github.io/langgraph/concepts/human_in_the_loop/) |

**Practice:** [HF Agents Course (hands-on units + final assignment)](https://huggingface.co/learn/agents-course) · [LangChain Academy labs](https://academy.langchain.com/courses/intro-to-langgraph) · Build: a 3-step agent with tools and a human approval step before any action.

**Production RAG**

| Topic | Free resources |
|---|---|
| Embedding models, dense vectors | [Sentence Transformers docs](https://sbert.net/) · [MTEB Leaderboard (model choice)](https://huggingface.co/spaces/mteb/leaderboard) |
| Chunking strategies & metadata | [Pinecone: Chunking strategies](https://www.pinecone.io/learn/chunking-strategies/) |
| Vector similarity, cosine similarity | [Pinecone: Vector similarity explained](https://www.pinecone.io/learn/vector-similarity/) |
| Vector indexes (HNSW etc.) | [Pinecone: Faiss/Vector search series](https://www.pinecone.io/learn/series/faiss/) |
| Vector DB — Qdrant | [Qdrant docs](https://qdrant.tech/documentation/) |
| Vector DB — pgvector | [pgvector README](https://github.com/pgvector/pgvector) |
| Experiments — FAISS / Chroma | [FAISS](https://faiss.ai/) · [Chroma docs](https://docs.trychroma.com/) |
| Hybrid search (BM25 + semantic) | [Qdrant: Hybrid search](https://qdrant.tech/articles/hybrid-search/) · [Elastic: BM25 explained](https://www.elastic.co/blog/practical-bm25-part-2-the-bm25-algorithm-and-its-variables) |
| Reranking | [Pinecone: Rerankers](https://www.pinecone.io/learn/series/rag/rerankers/) |
| Context construction / better retrieval | [Anthropic: Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) · [HF Cookbook: Advanced RAG](https://huggingface.co/learn/cookbook/en/advanced_rag) |
| Source citations & evidence grounding | [Claude Docs: Citations](https://docs.claude.com/en/docs/build-with-claude/citations) |
| RAG framework (only if needed) | [LlamaIndex docs](https://docs.llamaindex.ai/) |

**Practice:** [HF Cookbook notebooks (reproduce, then swap one component at a time)](https://huggingface.co/learn/cookbook/en/advanced_rag) · Build: RAG over your own `notes/` folder with citations; compare chunk sizes and with/without reranking.

**Milestone & Portfolio Project 1:** A **Production RAG + Tool-Using Agent** (e.g. an internal knowledge assistant or a customer/ops workflow agent) — with a clean API, structured output, citations, a HITL approval step and a short demo video.

---

### Stage 3 — Evaluation, Cost/Latency & Reliability Engineering (Weeks 10–12) — Hiring Differentiator

This stage is what separates a **reliable engineer** from a tutorial-learner.

**Must-read:** [Hamel Husain: Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/) · [Applied LLMs: What We Learned from a Year of Building](https://applied-llms.org/)

**Evals & Observability**

| Topic | Free resources |
|---|---|
| Golden test datasets, success criteria | [Claude Docs: Create strong empirical evaluations](https://docs.claude.com/en/docs/test-and-evaluate/develop-tests) |
| Task-specific metrics | [OpenAI: Evals guide](https://platform.openai.com/docs/guides/evals) |
| RAG retrieval & answer metrics | [Ragas: Metrics](https://docs.ragas.io/en/stable/concepts/metrics/) |
| Hallucination / faithfulness checks | [Ragas: Faithfulness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/) |
| Human evaluation & LLM-as-judge limitations | [Hamel Husain: LLM-as-a-Judge](https://hamel.dev/blog/posts/llm-judge/) · [Eugene Yan: Evaluating LLM-evaluators](https://eugeneyan.com/writing/llm-evaluators/) |
| Prompt regression tests, model comparison | [promptfoo: Getting started](https://www.promptfoo.dev/docs/getting-started/) |
| Tracing, logs, cost tracking | [Langfuse docs](https://langfuse.com/docs) · [OpenTelemetry Python](https://opentelemetry.io/docs/languages/python/) |

**Practice:** [promptfoo examples](https://github.com/promptfoo/promptfoo/tree/main/examples) · Build: a 30-question golden set for your RAG and track the score on every commit.

**Cost, Latency & Safety**

| Topic | Free resources |
|---|---|
| Model routing (cheap vs strong) | [RouteLLM](https://github.com/lm-sys/RouteLLM) · [LiteLLM: Router](https://docs.litellm.ai/docs/routing) |
| Prompt caching | [Claude Docs: Prompt caching](https://docs.claude.com/en/docs/build-with-claude/prompt-caching) · [OpenAI: Prompt caching](https://platform.openai.com/docs/guides/prompt-caching) |
| Token & latency optimization | [Claude Docs: Reduce latency](https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-latency) · [OpenAI: Latency optimization](https://platform.openai.com/docs/guides/latency-optimization) |
| Async workers / queues | [FastAPI: Background Tasks](https://fastapi.tiangolo.com/tutorial/background-tasks/) · [Celery: First steps](https://docs.celeryq.dev/en/stable/getting-started/first-steps-with-celery.html) |
| Prompt injection defense | [OWASP Top 10 for LLM Apps](https://genai.owasp.org/llm-top-10/) · [Simon Willison: Prompt injection series](https://simonwillison.net/series/prompt-injection/) |
| PII handling | [Microsoft Presidio](https://microsoft.github.io/presidio/) |
| Guardrails, jailbreak mitigation | [Claude Docs: Mitigate jailbreaks](https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks) · [NeMo Guardrails](https://docs.nvidia.com/nemo/guardrails/) |
| Output validation | [Pydantic: Validators](https://docs.pydantic.dev/latest/concepts/validators/) · [Instructor: Validation](https://python.useinstructor.com/concepts/reask_validation/) |

**Practice:** Build: add caching + cheap/strong model routing to Project 1 and measure cost and latency before/after; try to break your own app with prompt injection.

**Milestone & Portfolio Project 2:** Turn Project 1 into a **benchmarked & optimized Production AI Service** — a 50–100 question golden set with a before/after **accuracy, latency and cost** comparison report.

---

### Stage 4 — Math, Classical ML, NLP & Deep Learning / PyTorch (Weeks 13–22) — Deep Future-Proof Base

After the job-ready core, this stage builds the deep technical foundation that keeps me from being a surface-level wrapper developer. Math is always **code-first** — verify every concept in code.

**4.1 Math & Statistics (Code-First)**

**Main resources:** [3Blue1Brown](https://www.3blue1brown.com/) · [Khan Academy Math](https://www.khanacademy.org/math) · [Mathematics for Machine Learning (free book)](https://mml-book.github.io/)

| Topic | Free resources |
|---|---|
| Scalars, vectors, matrices | [3B1B: Essence of Linear Algebra](https://www.3blue1brown.com/topics/linear-algebra) · [Khan: Linear Algebra](https://www.khanacademy.org/math/linear-algebra) |
| Matrix multiplication, dot product | [3B1B: Matrix multiplication as composition](https://www.3blue1brown.com/lessons/matrix-multiplication) · [3B1B: Dot products](https://www.3blue1brown.com/lessons/dot-products) |
| Transpose, vector norms | [Mathematics for ML book (Ch. 2–3)](https://mml-book.github.io/) |
| Eigenvalues/eigenvectors (intro) | [3B1B: Eigenvectors and eigenvalues](https://www.3blue1brown.com/lessons/eigenvalues) |
| Functions, derivatives | [3B1B: Essence of Calculus](https://www.3blue1brown.com/topics/calculus) |
| Partial derivatives, gradients | [Khan: Multivariable Calculus](https://www.khanacademy.org/math/multivariable-calculus) |
| Chain rule | [3B1B: Chain rule and product rule](https://www.3blue1brown.com/lessons/chain-rule-and-product-rule) |
| Gradient descent | [3B1B: Gradient descent](https://www.3blue1brown.com/lessons/gradient-descent) · [Google MLCC: Gradient descent](https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent) |
| Mean, median, variance, std dev | [Khan: Statistics & Probability](https://www.khanacademy.org/math/statistics-probability) · [StatQuest](https://statquest.org/) |
| Probability, conditional probability, distributions, sampling | [Seeing Theory (visual)](https://seeing-theory.brown.edu/) |
| Correlation | [Khan: Statistics & Probability](https://www.khanacademy.org/math/statistics-probability) |
| Bayes' theorem | [3B1B: Bayes theorem](https://www.3blue1brown.com/lessons/bayes-theorem) |
| Loss functions | [Google MLCC: Loss](https://developers.google.com/machine-learning/crash-course/linear-regression/loss) |
| Learning rate | [Google MLCC: Hyperparameters](https://developers.google.com/machine-learning/crash-course/linear-regression/hyperparameters) |
| Overfitting/underfitting | [Google MLCC: Overfitting](https://developers.google.com/machine-learning/crash-course/overfitting) |

**Practice:** [Deep-ML (linear algebra & ML coding problems)](https://www.deep-ml.com/) · [Khan Academy practice exercises](https://www.khanacademy.org/math/linear-algebra) · Implement every concept in NumPy (dot product, gradient descent from scratch).

**4.2 Machine Learning Fundamentals**

**Main courses:** [Google ML Crash Course](https://developers.google.com/machine-learning/crash-course) · [Kaggle: Intro to ML](https://www.kaggle.com/learn/intro-to-machine-learning) · [ISLP (free book)](https://www.statlearning.com/)

| Topic | Free resources |
|---|---|
| Linear regression | [Google MLCC: Linear regression](https://developers.google.com/machine-learning/crash-course/linear-regression) |
| Logistic regression | [Google MLCC: Logistic regression](https://developers.google.com/machine-learning/crash-course/logistic-regression) |
| Decision trees | [Kaggle: Intro to ML](https://www.kaggle.com/learn/intro-to-machine-learning) · [scikit-learn: Decision Trees](https://scikit-learn.org/stable/modules/tree.html) |
| Random forests | [scikit-learn: Ensembles](https://scikit-learn.org/stable/modules/ensemble.html) |
| K-means clustering | [scikit-learn: Clustering](https://scikit-learn.org/stable/modules/clustering.html) |
| Dimensionality reduction, PCA | [scikit-learn: Decomposition (PCA)](https://scikit-learn.org/stable/modules/decomposition.html) · [StatQuest YouTube](https://www.youtube.com/@statquest) |
| Train/validation/test, cross-validation | [scikit-learn: Cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) |
| Accuracy, precision, recall, F1, confusion matrix, ROC-AUC | [Google MLCC: Classification](https://developers.google.com/machine-learning/crash-course/classification) |
| MAE/MSE & full metrics reference | [scikit-learn: Model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html) |
| Feature engineering | [Kaggle: Feature Engineering](https://www.kaggle.com/learn/feature-engineering) |
| Overfitting, data leakage, pipelines | [Kaggle: Intermediate ML](https://www.kaggle.com/learn/intermediate-machine-learning) |

**Practice:** [Kaggle Learn exercises](https://www.kaggle.com/learn/intro-to-machine-learning) · [Kaggle: Titanic](https://www.kaggle.com/competitions/titanic) · [Kaggle: House Prices](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques)

**4.3 NLP Basics**

**Main courses:** [Hugging Face LLM Course](https://huggingface.co/learn/llm-course) · [Stanford CS224N](https://web.stanford.edu/class/cs224n/) · [Speech and Language Processing (free book)](https://web.stanford.edu/~jurafsky/slp3/)

| Topic | Free resources |
|---|---|
| Text normalization, stemming, lemmatization, stop words | [NLTK Book: Ch. 3](https://www.nltk.org/book/ch03.html) |
| Tokenization and vocabulary | [HF LLM Course: Tokenizers (Ch. 6)](https://huggingface.co/learn/llm-course/chapter6/1) |
| N-grams, Bag of Words, TF-IDF | [scikit-learn: Text feature extraction](https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction) |
| Word embeddings | [Jay Alammar: Illustrated Word2vec](https://jalammar.github.io/illustrated-word2vec/) |
| Semantic similarity | [Sentence Transformers docs](https://sbert.net/) |
| Sequence modelling basics | [Colah: Understanding LSTMs](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) |

**Practice:** [HF LLM Course end-of-chapter quizzes](https://huggingface.co/learn/llm-course) · Build: compare TF-IDF search vs embedding search on the same documents.

**4.4 Deep Learning + PyTorch**

**Main courses:** [PyTorch Tutorials](https://pytorch.org/tutorials/) · [Learn PyTorch (Zero to Mastery, free book)](https://www.learnpytorch.io/) · [fast.ai](https://course.fast.ai/) · [Dive into Deep Learning](https://d2l.ai/)

| Topic | Free resources |
|---|---|
| Perceptrons, layers, weights, biases, activations | [3B1B: Neural Networks](https://www.3blue1brown.com/topics/neural-networks) · [Neural Networks and Deep Learning (free book)](http://neuralnetworksanddeeplearning.com/) |
| Forward propagation, backpropagation | [3B1B: Backpropagation](https://www.3blue1brown.com/lessons/backpropagation) · [Karpathy: micrograd (build backprop from scratch)](https://www.youtube.com/watch?v=VMj-3S1tku0) |
| Optimizers (SGD, Adam) | [D2L: Optimization chapter](https://d2l.ai/chapter_optimization/index.html) |
| Epochs, batch size, learning rate | [Google MLCC: Hyperparameters](https://developers.google.com/machine-learning/crash-course/linear-regression/hyperparameters) |
| Regularization and dropout | [D2L: Dropout](https://d2l.ai/chapter_multilayer-perceptrons/dropout.html) |
| Tensors, GPU/CPU | [PyTorch: Tensors](https://pytorch.org/tutorials/beginner/basics/tensorqs_tutorial.html) |
| Autograd | [PyTorch: Autograd](https://pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html) |
| Dataset/DataLoader | [PyTorch: Datasets & DataLoaders](https://pytorch.org/tutorials/beginner/basics/data_tutorial.html) |
| `nn.Module` | [PyTorch: Build the Neural Network](https://pytorch.org/tutorials/beginner/basics/buildmodel_tutorial.html) |
| Training/validation loops | [PyTorch: Optimizing Model Parameters](https://pytorch.org/tutorials/beginner/basics/optimization_tutorial.html) |
| Save/load checkpoints | [PyTorch: Save and Load the Model](https://pytorch.org/tutorials/beginner/basics/saveloadrun_tutorial.html) |
| Free GPU practice | [Google Colab](https://colab.research.google.com/) · [Kaggle Notebooks](https://www.kaggle.com/docs/notebooks) |

**Practice:** [Learn PyTorch exercises (every chapter)](https://github.com/mrdbourke/pytorch-deep-learning) · [Tensor Puzzles](https://github.com/srush/Tensor-Puzzles) · [D2L end-of-section exercises](https://d2l.ai/)

Practice ideas: house price prediction, customer churn prediction, spam/sentiment classifier, MNIST digit classifier, a simple neural network in pure NumPy.

**Milestone & Portfolio Project 3:** A clean **ML/DL model + pipeline** (e.g. tabular prediction or a text/DL classifier) — with reproducible code, an evaluation report, checkpoints and a prediction API.

---

### Stage 5 — Transformers, Fine-Tuning & Model Serving (Weeks 23–32) — Senior/LLM Engineer Depth

Understanding model architecture makes it possible to decide **when to fine-tune vs when to use RAG/prompting**, and how to serve and deploy models reliably.

**5.1 Transformers & LLM Internals**

**Main resources:** [Karpathy: Neural Networks Zero to Hero](https://karpathy.ai/zero-to-hero.html) · [Stanford CS336](https://stanford-cs336.github.io/) · [Stanford CS25](https://web.stanford.edu/class/cs25/)

| Topic | Free resources |
|---|---|
| RNN/LSTM basics | [Colah: Understanding LSTMs](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) |
| Attention: Query, Key, Value | [3B1B: Attention in transformers](https://www.3blue1brown.com/lessons/attention) · [Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) |
| Scaled dot-product, self-attention, multi-head | [Attention Is All You Need (paper)](https://arxiv.org/abs/1706.03762) · [The Annotated Transformer (code)](https://nlp.seas.harvard.edu/annotated-transformer/) |
| Positional encoding | [HF Blog: Designing Positional Encoding](https://huggingface.co/blog/designing-positional-encoding) |
| Encoder, decoder, transformer blocks, residuals, layer norm, FFN | [3B1B: Transformers explained](https://www.3blue1brown.com/lessons/gpt) · [Transformer Explainer (interactive)](https://poloclub.github.io/transformer-explainer/) · [LLM Visualization (3D)](https://bbycroft.net/llm) |
| Causal masking, autoregressive generation | [Karpathy: Let's build GPT from scratch](https://www.youtube.com/watch?v=kCc8FmEb1nY) · [nanoGPT](https://github.com/karpathy/nanoGPT) |
| Pretraining, next-token prediction | [Karpathy: Deep Dive into LLMs](https://www.youtube.com/watch?v=7xTGNNLPyMI) |
| Tokenizers, token IDs, BPE | [Karpathy: Let's build the GPT Tokenizer](https://www.youtube.com/watch?v=zduSFxRajkE) · [HF LLM Course: Ch. 6](https://huggingface.co/learn/llm-course/chapter6/1) |
| Context window, parameters, weights, inference | [HF LLM Course](https://huggingface.co/learn/llm-course) |
| Quantization | [Maarten Grootendorst: Visual Guide to Quantization](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-quantization) · [HF: Quantization overview](https://huggingface.co/docs/transformers/main/en/quantization/overview) |
| Model size, RAM/VRAM, inference cost | [EleutherAI: Transformer Math 101](https://blog.eleuther.ai/transformer-math/) |
| Open-weight vs hosted models & licenses | [HF: Model Cards](https://huggingface.co/docs/hub/model-cards) · [HF: Licenses](https://huggingface.co/docs/hub/repositories-licenses) |

**Practice:** [Build a Large Language Model From Scratch (code + exercises per chapter)](https://github.com/rasbt/LLMs-from-scratch) · Code along with [nanoGPT](https://github.com/karpathy/nanoGPT) and change one thing at a time.

Always check the current license, model card and commercial-use terms of every model (GPT, Claude, Llama, Qwen, Gemma, Mistral).

Practice: implement a small self-attention module in PyTorch/NumPy; text classification with a pretrained transformer.

**5.2 Fine-Tuning (LoRA / QLoRA)**

**Main course:** [HF LLM Course: Fine-tuning chapters](https://huggingface.co/learn/llm-course) · [Unsloth docs (free Colab notebooks)](https://docs.unsloth.ai/)

| Topic | Free resources |
|---|---|
| Pretraining vs fine-tuning; SFT & instruction tuning | [TRL: SFT Trainer](https://huggingface.co/docs/trl/sft_trainer) |
| Dataset preparation and quality | [HF Datasets docs](https://huggingface.co/docs/datasets/) |
| Overfitting, catastrophic forgetting | [Paper: LoRA Learns Less and Forgets Less](https://arxiv.org/abs/2405.09673) |
| Baseline vs fine-tuned evaluation | [promptfoo](https://www.promptfoo.dev/docs/getting-started/) (reuse the Stage 3 eval setup) |
| Hugging Face Transformers, Trainer | [Transformers docs](https://huggingface.co/docs/transformers) |
| PEFT, LoRA | [PEFT: LoRA conceptual guide](https://huggingface.co/docs/peft/main/en/conceptual_guides/lora) · [LoRA paper](https://arxiv.org/abs/2106.09685) |
| QLoRA, 4-bit training | [HF Blog: 4-bit & QLoRA](https://huggingface.co/blog/4bit-transformers-bitsandbytes) · [QLoRA paper](https://arxiv.org/abs/2305.14314) |
| TRL | [TRL docs](https://huggingface.co/docs/trl) |
| GPU memory constraints, free compute | [Google Colab](https://colab.research.google.com/) · [Kaggle Notebooks](https://www.kaggle.com/docs/notebooks) |

**Practice:** [smol-course (hands-on fine-tuning exercises)](https://github.com/huggingface/smol-course) · [Unsloth notebooks](https://docs.unsloth.ai/)

Practice: LoRA fine-tune a suitable open-weight model on a permitted instruction dataset and compare it against the baseline.

Fine-tuning is not the answer to every problem. In many use cases prompting or RAG gives better results at lower cost. Buying a local GPU is not necessary at the start; check the limits of available cloud notebooks/GPUs.

**5.3 Serving & Production Deployment**

| Topic | Free resources |
|---|---|
| Docker | [FastAPI in Containers (Docker)](https://fastapi.tiangolo.com/deployment/docker/) |
| Linux basics | [Linux Journey](https://linuxjourney.com/) · [MIT Missing Semester](https://missing.csail.mit.edu/) |
| VPS/server setup | [DigitalOcean: Initial Server Setup (Ubuntu)](https://www.digitalocean.com/community/tutorials/initial-server-setup-with-ubuntu) |
| GPU vs CPU inference, model loading | [HF: LLM inference optimization](https://huggingface.co/docs/transformers/main/en/llm_optims) |
| Batching, streaming, concurrency | [Anyscale: Continuous batching](https://www.anyscale.com/blog/continuous-batching-llm-inference) |
| Memory/VRAM estimation | [EleutherAI: Transformer Math 101](https://blog.eleuther.ai/transformer-math/) |
| Latency vs throughput | [vLLM docs](https://docs.vllm.ai/) |
| Authentication | [FastAPI: Security](https://fastapi.tiangolo.com/tutorial/security/) |
| Rate limiting | [SlowAPI](https://slowapi.readthedocs.io/) |
| Secrets management | [OWASP: Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) |
| Logging and monitoring | [Python Logging HOWTO](https://docs.python.org/3/howto/logging.html) · [Prometheus overview](https://prometheus.io/docs/introduction/overview/) |
| Local serving — Ollama / llama.cpp | [Ollama](https://ollama.com/) · [llama.cpp](https://github.com/ggml-org/llama.cpp) |
| Production serving — vLLM / TGI | [vLLM Quickstart](https://docs.vllm.ai/en/latest/getting_started/quickstart.html) · [HF TGI](https://huggingface.co/docs/text-generation-inference/) |

**Practice:** Build: serve a small model with Ollama behind a FastAPI endpoint with auth + rate limiting, then load-test it and record latency/throughput.

Practice: serve a small open-weight model locally or in the cloud, call it through a FastAPI endpoint, and measure latency, memory and throughput.

**Milestone & Capstone Project: AI Business Growth Advisor** — research pipeline + evidence/analysis + RAG/LLM + deterministic scoring + report/dashboard/workflow; with an architecture diagram, eval results and a live walkthrough. (Architecture: see Section 6)

---

### Stage 6 — Ongoing Job & Career Execution (Continuous, from Stage 2 onwards)

Staying visible in the market while learning makes getting hired much easier.

| Topic | Free resources |
|---|---|
| Writing a good README | [Make a README](https://www.makeareadme.com/) |
| Architecture diagrams | [Excalidraw](https://excalidraw.com/) · [Mermaid (diagrams as code, renders on GitHub)](https://mermaid.js.org/) |
| 60–90 sec demo video | [OBS Studio](https://obsproject.com/) |
| Remote job boards | [Wellfound](https://wellfound.com/jobs) · [YC Work at a Startup](https://www.workatastartup.com/) · [We Work Remotely](https://weworkremotely.com/) · [Remote OK](https://remoteok.com/) · [HN: Who is hiring](https://news.ycombinator.com/submitted?id=whoishiring) |
| Staying up to date | [Simon Willison's blog](https://simonwillison.net/) · [Latent Space](https://www.latent.space/) · [HF Daily Papers](https://huggingface.co/papers) · [Chip Huyen's blog](https://huyenchip.com/blog/) |

**Practice:** Write a proper README (setup, architecture, results) for your Week 1 exercises using [Make a README](https://www.makeareadme.com/) · draw Project 1's architecture in [Excalidraw](https://excalidraw.com/) or [Mermaid](https://mermaid.js.org/) · record a 60–90 sec demo with [OBS Studio](https://obsproject.com/) · send 5 targeted applications or outreach messages every week after Stage 2.

**Proof of Work**
- Every major project repo has a README, architecture diagram, setup guide and test/eval results
- A 60–90 second English demo video

**Targeted Remote Outreach**
- Wellfound, YC Startup Jobs (Work at a Startup), remote job boards
- Apply to relevant AI/backend/agent roles on LinkedIn/X
- Focused technical outreach to CTOs/founders (showing project and eval results)

**Continuous Adaptation**
- When new models/libraries appear, hold on to the core concepts — data flow, state, evals, cost/latency, security
- Never restart from zero; map each new tool onto existing concepts

---

## 3. Advanced Specialization (after Stage 5)

No need to learn all of these at once.

**Advanced LLM Engineering**

| Topic | Free resources |
|---|---|
| Advanced RAG, query rewriting, hybrid retrieval | [HF Cookbook: Advanced RAG](https://huggingface.co/learn/cookbook/en/advanced_rag) |
| Graph RAG | [Microsoft GraphRAG](https://microsoft.github.io/graphrag/) |
| Long-context strategies | [Anthropic: Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) |
| Agentic workflows, multi-agent systems | [Anthropic: How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) |
| Constrained decoding | [Outlines](https://dottxt-ai.github.io/outlines/) |
| Multimodal LLMs, vision and audio | [HF Computer Vision Course](https://huggingface.co/learn/computer-vision-course) · [HF Audio Course](https://huggingface.co/learn/audio-course) |
| LLM security | [OWASP GenAI Security Project](https://genai.owasp.org/) |

**Practice:** [Gandalf (prompt-injection challenge game)](https://gandalf.lakera.ai/) · Build [GraphRAG](https://microsoft.github.io/graphrag/) over your own notes and compare it with your Stage 2 RAG · force schema-valid output with [Outlines](https://github.com/dottxt-ai/outlines) on a local model.

**Model Training / Research**

| Topic | Free resources |
|---|---|
| Data curation, pretraining pipelines | [HF: FineWeb dataset write-up](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1) |
| Scaling laws | [Chinchilla paper](https://arxiv.org/abs/2203.15556) |
| Mixed precision, gradient accumulation | [PyTorch AMP](https://pytorch.org/docs/stable/amp.html) |
| Distributed training, checkpointing | [HF: The Ultra-Scale Playbook](https://huggingface.co/spaces/nanotron/ultrascale-playbook) |
| Research paper reproduction | [HF Daily Papers](https://huggingface.co/papers) · [nanoGPT](https://github.com/karpathy/nanoGPT) |

**Practice:** Train [nanoGPT](https://github.com/karpathy/nanoGPT) on your own dataset · study [modded-nanogpt (speedrun)](https://github.com/KellerJordan/modded-nanogpt) and try one of its tricks · read [llm.c](https://github.com/karpathy/llm.c) · reproduce one result from a paper on [HF Daily Papers](https://huggingface.co/papers).

**AI Infrastructure**

| Topic | Free resources |
|---|---|
| GPU architecture, CUDA | [GPU MODE lectures](https://github.com/gpu-mode/lectures) · [CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/) |
| Triton | [Triton tutorials](https://triton-lang.org/main/getting-started/tutorials/index.html) |
| vLLM internals, PagedAttention, KV cache | [vLLM blog: PagedAttention](https://blog.vllm.ai/2023/06/20/vllm.html) |
| Continuous batching | [Anyscale: Continuous batching](https://www.anyscale.com/blog/continuous-batching-llm-inference) |
| Tensor parallelism, distributed inference | [HF: The Ultra-Scale Playbook](https://huggingface.co/spaces/nanotron/ultrascale-playbook) |
| Quantization methods | [Maarten Grootendorst: Visual Guide to Quantization](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-quantization) |
| Kubernetes | [Kubernetes Basics tutorial](https://kubernetes.io/docs/tutorials/kubernetes-basics/) |

**Practice:** [GPU Puzzles](https://github.com/srush/GPU-Puzzles)

CUDA/C++/distributed training are specialized advanced topics — not required at the start.

---

## 4. Language and Tool Priority

| Language / Tool | Why | Priority | When |
|---|---|---|---|
| Python | AI/ML/LLM ecosystem | Essential | Stage 1 |
| uv | Environment/package management | Essential | Stage 1 |
| Pydantic | Schema validation, structured outputs | Essential | Stage 1–2 |
| FastAPI | Python API services | Essential | Stage 1 |
| SQL / PostgreSQL | Data storage/querying, pgvector | Important | Stage 1 |
| Git / Docker | Version control, reproducible deployment | Important | Stage 1, 5 |
| JavaScript | Existing frontend/backend | Already know | — |
| Bash/Linux | Development/deployment | Important | Ongoing |
| NumPy / Pandas | Numerical computing, data processing | Essential | Stage 1, 4 |
| LLM SDKs + Instructor + MCP | LLM apps, structured output, tools | Essential | Stage 2 |
| LangGraph / PydanticAI | Stateful agents/workflows | Important | Stage 2 |
| Qdrant / pgvector | Vector search for RAG | Essential | Stage 2 |
| promptfoo / Ragas / Langfuse | Evals and observability | Essential | Stage 3 |
| scikit-learn | Traditional ML | Essential | Stage 4 |
| PyTorch | Deep learning/training | Essential for LLM engineering | Stage 4–5 |
| Hugging Face (Transformers, PEFT, TRL) | Models, tokenizers, datasets, fine-tuning | Essential | Stage 5 |
| vLLM / Ollama / TGI | Model serving | Important | Stage 5 |
| CUDA | GPU optimization | Advanced | Specialization |
| C++ | Some low-level infrastructure work | Optional/advanced | Specialization |

No need to start with C++, Rust, CUDA or TensorFlow. Start with Python + LLM APIs, then PyTorch.

---

## 5. Estimated Timeline

Approximate, assuming part-time study (2–3 hours/day):

| Stage | Weeks | Duration | Outcome |
|---|---|---:|---|
| 1. Python & Backend Foundation | 1–3 | 3 weeks | Production-style Python + FastAPI |
| 2. LLM Engineering, Agents & RAG | 4–9 | 6 weeks | **Job-ready core** + Project 1 |
| 3. Evals, Cost/Latency & Reliability | 10–12 | 3 weeks | Hiring differentiator + Project 2 |
| 4. Math, ML, NLP & Deep Learning | 13–22 | 10 weeks | Deep foundation + Project 3 |
| 5. Transformers, Fine-Tuning & Serving | 23–32 | 10 weeks | LLM Engineer depth + Capstone |
| 6. Career Execution | Week 9+ | Continuous | Visibility, interviews, offers |

Target: **job-ready in ~12 weeks** and a **solid LLM Engineer foundation in ~8 months (32 weeks)**. Taking longer on a stage is fine — the timeline is a guide, not a deadline. Research or infrastructure specialization takes longer. Finishing courses is not enough — real projects, debugging, evaluation and deployment experience are what count.

---

## 6. Portfolio Projects

Every project published on GitHub includes a README, architecture diagram, setup guide, test/eval results and a 60–90 second demo video.

**Core (must-have)**

| # | Project | Stage | Demonstrates |
|---|---|---|---|
| 0 | Clean FastAPI service + data summary script | 1 | Production Python habits |
| 1 | Production RAG + Tool-Using Agent | 2 | Chunking, embeddings, vector DB, hybrid search, reranking, citations, tools, HITL |
| 2 | Benchmarked & Optimized AI Service | 3 | Golden set, before/after accuracy/latency/cost, tracing, guardrails |
| 3 | ML/DL Model + Pipeline | 4 | Data cleaning, training, evaluation, checkpoints, prediction API |
| 4 | **AI Business Growth Advisor (Capstone)** | 5 | The full stack together |

**Optional (to show depth)**
- **Transformer NLP App:** pretrained transformer, tokenizer, text classification.
- **Fine-tuned LLM:** permitted dataset, baseline, LoRA/QLoRA, comparison and compute notes.
- **Self-hosted LLM Service:** vLLM/Ollama, FastAPI, Docker, auth, rate limits, latency/throughput report.

Capstone architecture:

```text
Business Website + Public Business Data
                 ↓
          Research Pipeline
                 ↓
          Evidence Collection
                 ↓
       Business / Competitor Analysis
                 ↓
             LLM + RAG
                 ↓
       AI Opportunity Discovery
                 ↓
        Deterministic Scoring
                 ↓
     Report + Dashboard + Workflow
                 ↓
       Agency Implementation
```

Capstone deliverables: architecture diagram, eval results, live walkthrough.

---

## 7. Weekly Routine & Execution Rules (No Burnout, No Shortcuts)

**Daily pace:** 2–3 hours of focused work:

```text
45 min  — Theory / docs
60 min  — Hands-on coding
30 min  — Project implementation
15 min  — Notes and revision
```

Every week:
- At least one coding exercise
- One measurable improvement to a project
- Meaningful GitHub commits
- Short learning notes
- A self-test on earlier topics
- (After Stage 2) a few targeted applications/outreach messages

**Practice method (for every topic):**
1. **Drill (20–30 min/day):** small exercises on exactly that topic — see the **Practice:** line under each topic group.
2. **Build (2–3×/week):** combine topics into something useful (e.g. dict + file + JSON → a contact-book CLI; async + httpx → a URL health checker; port an old JS script to Python).
3. **Test + explain:** write pytest tests for your code and 3–4 lines of notes in your own words.
4. **Every Sunday:** redo 2 problems from last week without looking.

**Golden rule:** Never get stuck just watching tutorial videos. After every topic: write the code by hand, break it, debug it, and check whether I can explain it in my own words. When learning math, verify concepts in code.

---

## 8. First 90 Days — Practical Target

**Month 1 (Weeks 1–4)**
- Python core, type hints, async/await
- `uv`, Pydantic, FastAPI, Git/Docker basics
- SQL/PostgreSQL, NumPy/Pandas basics
- Mini-project: FastAPI service + data summary script
- First streaming + structured-output call with an LLM API

**Month 2 (Weeks 5–8)**
- Tool calling, retries/fallbacks, MCP
- Stateful agent + HITL with LangGraph/PydanticAI
- Production RAG: chunking, embeddings, Qdrant/pgvector, hybrid search, reranking, citations
- Start building Portfolio Project 1

**Month 3 (Weeks 9–12)**
- Finish Project 1 + demo video, GitHub README
- Golden test set, promptfoo/Ragas evals, Langfuse tracing
- Model routing, caching, prompt injection defense, PII guardrails
- Portfolio Project 2: before/after benchmark report
- Start job outreach (Wellfound, YC, LinkedIn/X)
- One working AI feature in AI Business Growth Advisor

Then move on to Stage 4 (math, ML, deep learning) and Stage 5 (transformers, fine-tuning, serving).

---

## 9. Career Path

```text
Existing JavaScript / React / Node.js
                 ↓
      Python + Modern Backend Workflow
                 ↓
   LLM APIs + Agents + Production RAG
                 ↓
  Evals + Cost/Latency + Reliability
                 ↓
       AI Application Engineer  ← job-ready (~12 weeks)
                 ↓
   Math + ML + NLP + Deep Learning
                 ↓
    Transformers + LLM Internals
                 ↓
   Fine-tuning + Serving + Deployment
                 ↓
            LLM Engineer
                 ↓
     Advanced LLM Specialization
```

Existing development experience is a big advantage. There is no need to relearn web/backend fundamentals; the time goes into Python, LLM engineering and AI/ML fundamentals.

---

## 10. Free Resource Directory

**Stage 1 — Python & Backend**
1. Python Tutorial — https://docs.python.org/3/tutorial/
2. CS50 Python — https://cs50.harvard.edu/python/
3. uv — https://docs.astral.sh/uv/
4. Pydantic — https://docs.pydantic.dev/
5. FastAPI — https://fastapi.tiangolo.com/tutorial/
6. PostgreSQL Tutorial — https://www.postgresql.org/docs/current/tutorial.html
7. SQLBolt — https://sqlbolt.com/
8. NumPy — https://numpy.org/learn/
9. Pandas — https://pandas.pydata.org/docs/getting_started/
10. Docker — https://docs.docker.com/get-started/

**Stage 2 — LLM Apps, Agents & RAG**
11. Claude docs — https://docs.claude.com/
12. OpenAI API docs — https://platform.openai.com/docs
13. Instructor — https://python.useinstructor.com/
14. Model Context Protocol — https://modelcontextprotocol.io/
15. LangGraph — https://langchain-ai.github.io/langgraph/
16. PydanticAI — https://ai.pydantic.dev/
17. Qdrant — https://qdrant.tech/documentation/
18. pgvector — https://github.com/pgvector/pgvector

**Stage 3 — Evals & Observability**
19. promptfoo — https://www.promptfoo.dev/docs/
20. Ragas — https://docs.ragas.io/
21. Langfuse — https://langfuse.com/docs
22. OpenTelemetry — https://opentelemetry.io/docs/

**Stage 4 — Math, ML & Deep Learning**
23. Khan Academy Math — https://www.khanacademy.org/math
24. 3Blue1Brown — https://www.3blue1brown.com/
25. StatQuest — https://statquest.org/
26. Google ML Crash Course — https://developers.google.com/machine-learning/crash-course
27. scikit-learn — https://scikit-learn.org/stable/tutorial/index.html
28. PyTorch — https://pytorch.org/tutorials/
29. fast.ai — https://course.fast.ai/
30. Dive into Deep Learning — https://d2l.ai/
31. Stanford CS224N — https://web.stanford.edu/class/cs224n/

**Stage 5 — Transformers, Fine-Tuning & Serving**
32. Illustrated Transformer — https://jalammar.github.io/illustrated-transformer/
33. Attention Is All You Need — https://arxiv.org/abs/1706.03762
34. Stanford CS336 — https://stanford-cs336.github.io/
35. Karpathy Zero to Hero — https://karpathy.ai/zero-to-hero.html
36. Hugging Face Learn — https://huggingface.co/learn
37. Hugging Face Transformers — https://huggingface.co/docs/transformers
38. Hugging Face PEFT — https://huggingface.co/docs/peft
39. Hugging Face TRL — https://huggingface.co/docs/trl
40. vLLM — https://docs.vllm.ai/
41. Ollama — https://ollama.com/

**Stage 6 — Career**
42. Wellfound — https://wellfound.com/jobs
43. YC Work at a Startup — https://www.workatastartup.com/

**Practice platforms**
44. Exercism Python — https://exercism.org/tracks/python
45. Codewars — https://www.codewars.com/
46. Advent of Code — https://adventofcode.com/
47. PG Exercises — https://pgexercises.com/
48. 100 NumPy exercises — https://github.com/rougier/numpy-100
49. Deep-ML — https://www.deep-ml.com/
50. Kaggle Competitions (start with Titanic) — https://www.kaggle.com/competitions/titanic
51. Tensor Puzzles — https://github.com/srush/Tensor-Puzzles
52. LLMs from Scratch — https://github.com/rasbt/LLMs-from-scratch
53. smol-course — https://github.com/huggingface/smol-course

**Resource note:** Course/documentation access is generally free. Hosted APIs, cloud GPUs, some datasets and deployment services may have usage charges or limits. Always check model licenses and dataset permissions before commercial use.
