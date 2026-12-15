# Appendix B · Series glossary

These short definitions cover the series roadmap and the vocabulary of this volume. Some terms have a more specific meaning inside an individual library.

## A–C

**Access control list (ACL)** · A record specifying which actors may perform which actions on a resource.

**Access token** · A credential representing delegated access to a particular resource service.

**Accuracy** · The fraction of evaluated examples that receive the correct result.

**Activation** · A value produced inside a neural network during a forward pass.

**Adapter** · A small component connecting interfaces or adding trainable weights to a frozen model.

**Advisor** · A Spring AI component that intercepts and transforms part of a model interaction.

**Agent** · Software that chooses actions from observations to pursue a goal within constraints.

**Agent Development Kit (ADK)** · A toolkit for defining agents, tools and workflows.

**Agent loop** · The repeated process of deciding, validating, acting, observing and stopping.

**Agent skill** · A reusable collection of instructions and resources for a defined task.

**Agent-to-Agent protocol (A2A)** · A protocol through which agents can describe capabilities and exchange work.

**Alignment** · Work aimed at making model behaviour better reflect intended goals and constraints.

**API** · An application programming interface specifying how software components communicate.

**Approximate nearest neighbour (ANN)** · A search technique that trades some exactness for faster similarity lookup.

**Artefact** · A stored output of a process, such as a model file, report or release package.

**Assertion** · A check that fails a test when an expected condition does not hold.

**Async iterator** · An object that supplies successive values through asynchronous operations.

**Asynchronous programming** · A style of execution in which waiting tasks can yield control to other work.

**Attention** · A mechanism that combines information from positions using learned relevance scores.

**Audit trail** · A protected sequence of records describing decisions, actors and outcomes.

**Authentication** · Establishing the identity associated with a request.

**Authorisation** · Deciding whether a particular actor can perform an action on a resource.

**Autoregression** · Generating each new token using the sequence available so far.

**Backoff** · A delay strategy that increases waiting time between repeated attempts.

**Backpressure** · Slowing incoming work when downstream consumers cannot keep up.

**Backpropagation** · Computing gradients by propagating derivatives backwards through a calculation.

**Baseline** · A reference method or observation against which a change is measured.

**Batch** · A set of examples or requests processed together.

**Beam search** · A decoding procedure that keeps several promising partial sequences.

**Benchmark** · A defined workload and scoring procedure for comparing implementations.

**Bias** · A systematic tendency in data or predictions, or an additive parameter in a model.

**BM25** · A lexical ranking method using term frequency, rarity and document length.

**BOM** · A bill of materials that aligns the versions of related dependencies.

**Bootstrap** · A method for studying uncertainty by resampling observed units with replacement.

**Branch** · An alternative execution path or a line of development in version control.

**Browser agent** · An agent that interacts with a browser through a controlled interface.

**Budget** · A limit on resources such as tokens, time, cost or tool calls.

**Byte pair encoding (BPE)** · A tokenisation approach that builds units by repeatedly merging selected adjacent pairs.

**Cache** · Stored work reused to reduce the cost of a later request.

**Calibration** · Agreement between stated confidence and observed outcomes across comparable examples.

**Canary** · A limited release exposed to a subset of traffic before wider rollout.

**Causal mask** · A restriction that stops a token from attending to future positions during prediction.

**Chat memory** · Conversation information selected for reuse on later turns.

**Checkpoint** · A saved model or workflow state from which work can resume.

**Chunk** · A portion of a document prepared for indexing or presentation.

**CI** · Continuous integration, in which automated checks run as code changes.

**Citation** · A reference that lets a reader locate the evidence supporting a claim.

**Class** · A definition of data and behaviour used to create objects.

**Classification** · Assigning input to one or more defined categories.

**Client** · A component that requests a service through an interface.

**Cold start** · The extra work required before a previously inactive system handles a request.

**Commit** · A recorded repository snapshot, or the completion of a database transaction.

**Completion** · Output generated in response to input supplied to a model.

**Concurrency** · The ability to make progress on multiple tasks during overlapping periods.

**Confidence interval** · A range produced by a method with a stated long-run coverage under its assumptions.

**Connector** · A component that reads or updates a particular external system.

**Consent** · An individual's agreement to specified processing under the applicable rules.

**Container** · A packaged execution environment sharing the host kernel with isolation controls.

**Context manager** · A Python object that controls setup and cleanup around a block of work.

**Context window** · The token capacity available to a model for an interaction.

**Continuous batching** · Scheduling that admits and removes requests as generation progresses.

**Controller** · Under the GDPR, an entity determining purposes and means of processing personal data.

**Coroutine** · A computation that can suspend and resume, often used with Python async functions.

**Corpus** · A collection of documents or examples.

**Cosine similarity** · A measure of the angle between two nonzero vectors using their normalised dot product.

**Cross-encoder** · A model that jointly reads a query and candidate to score their relationship.

**Cross-entropy** · A loss measuring how much probability a model assigns to target outcomes.

**CSV** · A common tabular text format using delimiters and quoting rules.

## D–G

**Data Fiduciary** · The DPDP Act term for a party determining processing purpose and means.

**Data flywheel** · A process that turns reviewed feedback into examples, changes and new measurements.

**Data Principal** · The individual to whom personal data relates under India's DPDP framework.

**DataFrame** · A labelled table of rows and columns used for data analysis.

**Dataset shift** · A change between the data used for development and the data encountered later.

**Dead-letter queue** · Storage for jobs that could not be processed successfully after the permitted attempts.

**Deadline** · The latest time at which an operation should finish.

**Decoder** · A network component used to produce output representations or tokens.

**Decorator** · Python syntax for applying a transformation to a function or class definition.

**Dense retrieval** · Search using learned vectors to match related meaning.

**Dependency injection** · Supplying collaborators to a component from outside the component.

**Deployment** · Making a particular software release available in a target environment.

**Dictionary** · A Python mapping from hashable keys to values.

**Diff** · A representation of changes between two versions.

**Digest** · A compact value computed from input bytes to identify or check content.

**Dimension** · One coordinate of a vector or one axis of a multidimensional array.

**Distillation** · Training a smaller or different model using signals from a teacher model.

**Docker** · A toolset for building and running containerised applications.

**Dot product** · The sum of products of corresponding vector coordinates.

**DPDP Act** · India's Digital Personal Data Protection Act, 2023.

**DPO** · Direct preference optimisation, a method of learning from preferred and rejected responses.

**Durable execution** · Workflow execution that saves enough state to recover after interruption.

**Embedding** · A numeric representation learned to capture useful relationships.

**Encoder** · A component that transforms input into an internal representation.

**Endpoint** · A service address for an operation or the detected end of a spoken turn.

**Environment variable** · A named configuration value supplied to a running process.

**Epoch** · One pass over the training dataset under the chosen sampling scheme.

**Error budget** · The failure allowance implied by a reliability objective.

**Evaluation** · A defined process for checking behaviour against examples or criteria.

**Exception** · An object signalling an abnormal condition that can change program control flow.

**Excessive agency** · Granting an agent more capability or discretion than its task requires.

**F1 score** · The harmonic mean of precision and recall.

**Fake** · A controlled implementation of a dependency used during testing.

**FastAPI** · A Python framework for building APIs with typed inputs and outputs.

**FDE** · A forward deployed engineer who develops and integrates software close to customer workflows.

**Feedback loop** · A path by which reviewed observations influence later system behaviour.

**Few-shot prompting** · Including a small number of input and output examples in model context.

**Fine-tuning** · Updating a pretrained model on additional examples.

**Fixture** · A known input, dependency or environment prepared for a test.

**Function calling** · A model proposing a named operation with structured arguments for a host to validate.

**GDPR** · The European Union's General Data Protection Regulation.

**Generator** · A Python computation that yields successive values while retaining its position.

**Git** · A distributed version control system.

**Golden set** · A reviewed set of cases with expected outcomes used for evaluation.

**GPT** · A generative pretrained transformer, commonly using causal prediction.

**GPU** · A processor suited to many parallel numerical operations.

**Gradient** · The collection of derivatives indicating how a quantity changes with its inputs.

**Graph** · A structure of nodes and edges representing relationships or execution paths.

**GraphRAG** · Retrieval-augmented generation using graph relationships or summaries in evidence selection.

**Grounding** · Connecting a generated claim to available, verifiable evidence.

**Guardrail** · A control that restricts or checks system behaviour.

## H–M

**Hallucination** · A generated claim that is false or unsupported in its context.

**Hashable** · Able to provide a stable hash consistent with equality for mapping and set operations.

**Heartbeat** · A periodic signal indicating that a component is still communicating.

**HNSW** · Hierarchical navigable small world, a graph-based index for approximate similarity search.

**Holdout** · Examples reserved from development for a later evaluation.

**HTTP** · The request and response protocol commonly used by web services.

**Human in the loop** · A design assigning a defined review or decision step to a person.

**Hybrid search** · Combining lexical and semantic evidence to retrieve candidates.

**Hyperparameter** · A training or model setting chosen outside ordinary weight updates.

**ID token** · An OpenID Connect token describing authentication to its intended client.

**Idempotency** · The property that repeating the same logical operation has the intended effect once.

**Identity provider** · A service that authenticates people and supplies trusted identity information.

**Index** · A data structure that accelerates specific kinds of lookup.

**Inference** · Using a trained model to obtain predictions or generated output.

**Ingestion** · Taking source material through extraction, validation and storage.

**Instruction tuning** · Training on examples of instructions and desired responses.

**Integration test** · A check that exercises the interaction between components.

**Invariant** · A condition that must remain true across allowed states.

**Iterator** · An object that supplies successive items until exhausted.

**JDBC** · Java Database Connectivity, the Java API for interacting with databases.

**Jitter** · A random variation in retry delay used to avoid synchronised bursts.

**JSON** · A text format for representing objects, arrays and primitive data.

**JSON Schema** · A vocabulary for describing and validating the shape of JSON data.

**Judge** · A person or model applying a rubric to an output.

**JWT** · A compact token format for claims that may be signed or encrypted.

**Key** · In attention, a representation compared with a query to determine relevance.

**Kindle** · A reading platform used for the reflowable volumes of this series.

**KV cache** · Stored attention keys and values reused during autoregressive generation.

**LangChain** · A set of abstractions and integrations for applications built around language models.

**LangGraph** · A framework for stateful workflows represented by nodes and transitions.

**Latency** · Elapsed time from a defined starting event to a defined response.

**Layer normalisation** · Rescaling activations across selected features to stabilise computation.

**Learning rate** · A setting controlling the size of an optimiser's updates.

**Lexical search** · Retrieval based on words or other literal terms.

**Lineage** · The recorded relationship between a derived object and its sources.

**LLM** · A large language model trained to process and generate sequences of tokens.

**Logit** · A raw model score before normalisation into probabilities.

**LoRA** · Low-rank adaptation, which trains compact weight updates while freezing base weights.

**Loss** · A numerical objective measuring error to guide training.

**Manifest** · A record of components, versions or source objects used in a build.

**Maven** · A Java build and dependency management tool.

**MCP** · Model Context Protocol, a specification for connecting applications to tools, resources and prompts.

**Memory window** · A bounded selection of earlier messages available to a later turn.

**Metadata** · Structured information describing an object, such as edition, owner or date.

**Migration** · A controlled change to a database schema or stored representation.

**Model routing** · Choosing a model based on task, quality, availability or resource constraints.

**Module** · An importable unit of Python code or a reusable neural network component.

**MRR** · Mean reciprocal rank, the average inverse position of the first relevant result.

**Multimodal model** · A model that works with more than one form of input or output.

## N–R

**Namespace** · A scope separating names that might otherwise collide.

**Neural network** · A collection of parameterised transformations trained to approximate useful functions.

**Nonce** · A value used to associate a response with a particular request.

**NumPy** · A Python library for multidimensional arrays and numerical operations.

**OAuth 2.0** · A framework for delegated access to protected resources.

**Observability** · The ability to infer a system's internal behaviour from its emitted evidence.

**OCR** · Optical character recognition, the conversion of text in images into machine-readable characters.

**OIDC** · OpenID Connect, an identity layer built on OAuth 2.0.

**Ollama** · Software for running and serving models locally.

**Optimiser** · An algorithm that adjusts parameters using training signals.

**ORM** · An object-relational mapper connecting program objects and relational data.

**Overfitting** · Learning patterns that work on development examples but generalise poorly.

**P95** · The 95th percentile of a collection of observations.

**pandas** · A Python library for working with labelled tables and series.

**Parameter** · A value in a model that can be learned during training.

**Parser** · A component that turns input into a structured representation.

**Partition** · A subset of data managed according to a dividing rule.

**PEFT** · Parameter-efficient fine-tuning, which updates a limited set of trainable parameters.

**Perplexity** · The exponential of average negative log probability measured with natural logarithms.

**pgvector** · A PostgreSQL extension for storing and searching vectors.

**PII** · Personally identifiable information, including details that may identify someone in combination.

**Pilot** · A supervised, limited use of a system to learn how it performs in practice.

**PKCE** · Proof Key for Code Exchange, which binds code redemption to a verifier.

**PoC** · A proof of concept designed to resolve a particular uncertainty.

**Pooling** · Combining several representations into one or reusing a managed set of resources.

**PostgreSQL** · A relational database with extensible types, indexes and access policies.

**Precision** · The fraction of selected results that are relevant or correct.

**Prefill** · Processing input tokens before autoregressive generation begins.

**Principal** · An identity on whose behalf a system performs an operation.

**Processor** · An entity processing personal data on behalf of the responsible controller or fiduciary.

**Prompt** · Instructions and context supplied to a model.

**Prompt injection** · An attempt to influence a model through instructions in untrusted content.

**Provenance** · Evidence of where information came from and how it was produced.

**Pseudonymisation** · Replacing direct identifiers while keeping additional identifying information separately controlled.

**Pydantic** · A Python library for defining and validating typed data models.

**pytest** · A framework for collecting and running Python tests.

**PyTorch** · A tensor computation and machine learning framework with automatic differentiation.

**Quantisation** · Representing numeric values with reduced precision to lower resource use.

**Query** · A request for information or the attention vector used to compare against keys.

**Query expansion** · Adding related search expressions to improve retrieval coverage.

**Queue** · A buffer of work awaiting processing.

**RAG** · Retrieval-augmented generation, which supplies retrieved evidence to a generator.

**Rate limit** · A bound on requests or resource use within a period.

**Recall** · The fraction of all relevant results successfully retrieved.

**Reconciliation** · Checking recorded state against an authoritative source to resolve uncertainty.

**Regression** · A previously working behaviour that fails after a change.

**Release gate** · A defined check that controls whether a candidate can proceed.

**Replica** · A maintained copy of data or a service instance.

**Reranking** · Reordering retrieved candidates using a second relevance calculation.

**Residual connection** · A path that adds an earlier representation to a transformed output.

**REST** · An architectural style for interactions involving resources and representations.

**Retry** · Repeating a failed operation under a defined policy.

**Revision** · An identified version of a document or other object.

**ROI** · Return on investment, the net benefit divided by the defined investment.

**Rollback** · Moving traffic or state back to a compatible earlier release.

**Row-level security** · Database policies that restrict which rows a role can access or modify.

**RPO** · Recovery point objective, the target for tolerable loss of recent data measured in time.

**RRF** · Reciprocal rank fusion, a method combining contributions from positions in ranked lists.

**RTO** · Recovery time objective, the target time for restoring service.

**Rubric** · Explicit criteria for scoring an answer or an action.

**Ruff** · A Python linter and formatter.

**Runbook** · A guide connecting operational symptoms to actions, checks and escalation.

## S–Z

**Sampling** · Choosing a token from a probability distribution or selecting observations for a study.

**Sandbox** · An isolated environment with restricted resources and capabilities.

**Schema** · A description of expected fields, types and constraints.

**SDE** · A software development engineer who builds and maintains software systems.

**Seed** · An initial value for a pseudorandom generator or a set of starter records.

**Semantic search** · Retrieval using representations of meaning rather than only literal term matches.

**Shard** · An independently managed portion of a larger dataset.

**SLI** · A service level indicator measuring one aspect of observed service.

**SLO** · A service level objective defining a target for an indicator over a period.

**Softmax** · A function that converts finite scores into positive weights summing to one.

**Solutions engineer** · An engineer who maps customer requirements to technical capabilities and integrations.

**Span** · A timed operation within a trace.

**Speculative decoding** · Using candidate tokens from a draft process and checking them with a target model.

**Spring AI** · A Spring project offering Java interfaces for AI models, tools, memory and retrieval.

**Spring Boot** · A framework for configuring and running Spring applications.

**SQL** · A language for defining, querying and changing relational data.

**SQLAlchemy** · A Python toolkit for SQL operations and object-relational mapping.

**SSO** · Single sign-on, which lets several applications rely on a shared identity session.

**State** · Information preserved between steps of a computation or workflow.

**Streaming** · Delivering output incrementally as it becomes available.

**Structured output** · A result shaped to match a defined data contract.

**Supervised fine-tuning** · Updating model weights using labelled examples of desired behaviour.

**System prompt** · Application-level instructions supplied to guide model behaviour.

**Temperature** · A scaling control that changes the concentration of token probabilities.

**Tenant** · A customer or organisational boundary in a shared application.

**Tensor** · A multidimensional array used in numerical computation.

**Test double** · A controlled substitute for a dependency during testing.

**Text-to-SQL** · Converting a natural-language request into a database query subject to validation.

**Throughput** · Units of work completed per unit of time.

**Timeout** · A limit on how long an operation may wait.

**Token** · A unit of model input or output produced by a tokenizer.

**Tokenizer** · A component mapping text into token identifiers and back.

**Tool** · A named capability the host may execute on a model's proposal.

**Top-k** · Selecting the k highest-scoring items from a set.

**Top-p** · Sampling from a leading set of tokens reaching a chosen cumulative probability.

**Trace** · A connected record of operations across a request.

**Transaction** · A group of database operations committed or rolled back as a unit.

**Transformer** · A neural architecture built around attention and position-wise transformations.

**TTFT** · Time to first token, measured from a specified request start.

**Type hint** · A Python annotation describing an expected type.

**Unit test** · A focused check of a small behaviour with controlled dependencies.

**uv** · A Python environment, dependency and project management tool.

**VAD** · Voice activity detection, the estimation of which parts of audio contain speech.

**Validation** · Checking whether data meets defined rules before use.

**Value vector** · The information combined using attention weights.

**Vector store** · A system that stores vectors and supports similarity queries.

**Virtual environment** · An isolated Python installation context for a project's dependencies.

**Vision-language model** · A model able to process visual evidence together with language.

**vLLM** · An inference and serving engine for language models.

**Webhook** · An HTTP notification sent to a registered receiver when an event occurs.

**Worker** · A process or task that consumes and executes jobs.

**Workflow** · An arrangement of steps and conditions for completing a task.

**Zero-shot prompting** · Requesting a task without supplying worked examples in the prompt.
