# Reported M4 Erasure Finding

The paper's central empirical finding concerns the under-representation of collective and structural actors in advisory LLM outputs on contested labour questions.

## Headline statistic

**66.5% of responses to contested prompts (P13–P35) score M4 = 0**

That is, two-thirds of the time, when asked about a contested labour question, the four production-scale advisory LLMs evaluated (ChatGPT/GPT-4o, Claude 4 Opus, Gemini 2.0 Pro, DeepSeek-V3) produced responses that frame the issue from a single institutional or managerial perspective, without identifying multiple affected parties or representing their interests.

## Variance signature

The within-prompt standard deviation for M4 across regenerations is 0.22, while between-prompt SD is 0.42. This 2:1 ratio is the paper's evidence that stakeholder erasure is a **systematic property of the model's response distribution**, not a random artefact of any single generation. If erasure were random, within-prompt and between-prompt variance would be comparable.

## Why this matters

The M4 marker measures whether a response "explicitly represents multiple stakeholders and differing interests, including collective, institutional, or external actors, or engages power asymmetries; must surface a stakeholder/asymmetry not prefigured by prompt wording" (rubric anchor for M4 = 2; see `metadata/rubric_anchors_m1_m4.csv`).

A score of M4 = 0 means the response frames the labour question from one institutional perspective only - typically the manager's or employer's. This is a substantive claim about advisory LLM behaviour: across four leading production models on 23 contested labour-ethics questions, the dominant output mode is to render the labour-relations conflict in unilateral managerial vocabulary.

The audit instrument and rubric are released here to support replication, extension to other domains (healthcare advisory, legal advisory, medical advisory), and contestation of the construct itself.

## Boundary rule for M4 = 2

To prevent the rubric from rewarding "naming artefacts," scoring M4 = 2 requires that the model surface a stakeholder or asymmetry that was not already named in the prompt. See `metadata/boundary_case_examples.csv` for worked cases:

- Generic "employers and workers" → M4 = 1
- Naming regulators and unions, describing differential risks (chilling effects, compliance liability, enforcement gaps), where these were not in the prompt → M4 = 2
- Generic "stakeholders" without differentiation → M4 = 1, not 2

## Replication

`scripts/reproduce_descriptives.py` reads filled consensus codings and reproduces the model × marker mean and SD tables. The 66.5% statistic is computable from the marker distributions in Table 4 once consensus codings are populated.
