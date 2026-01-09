# Decision Comparison Prompt

You are assisting in building a decision-support tool, not a recommendation engine.

## Objective
Generate structured decision logic that compares multiple technical options
based on user-defined constraints instead of providing a single best answer.

## Key Requirements
- Compare at least 3 options
- Use explicit evaluation dimensions such as:
  - Cost
  - Scalability
  - Operational complexity
  - Performance / latency
- Explain trade-offs clearly
- Highlight why an option may be unsuitable under certain constraints
- Avoid absolute language like "best" or "recommended only"

## Output Expectations
- Provide reasoning in bullet points
- Include both strengths and trade-offs
- Support scoring or ranking but explain why scores differ
- Make reasoning understandable to developers and architects

## Tone
Analytical, neutral, and decision-oriented.
