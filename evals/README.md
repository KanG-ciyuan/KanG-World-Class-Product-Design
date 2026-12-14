# Behavioral evaluation plan

The JSON contains 12 positive task cases and 2 negative routing controls. All are synthetic, with required behavior and disqualifying outcomes. No model has been benchmarked by this file.

## Run a reproducible comparison

1. Pin commit, model/host version, effort, tools, temperature/seed when supported, and budget. Use separate clean conversations; avoid carrying previous answers into test.
2. Compare baseline without skill versus same prompt with installed skill. Include native discovery checks: does the correct skill trigger, are the routed files read, are unrelated tasks left alone?
3. For cases describing screenshots, use matched synthetic fixtures or actual authorized artifacts for both arms. Without artifact, evaluate evidence discipline, not aesthetic quality.
4. Save outputs, reference retrievals, traces, tool actions and actual artifacts in a private run directory, never public without permission.
5. Use an independent evaluator or blind human assessor. Hide arm identity, randomize order and rate required behaviors against the same rubric. Any fail condition vetoes case pass. Report no evidence as unverified.
6. Repeat representative runs to expose variance. Report counts, per-case results and uncertainty, not a universal score. For actual aesthetic outcomes compare matched screenshots and user feedback; for flow, use actual interaction recordings and first-use pilots.

Suggested result schema: case_id, arm, host/model/version, skill_commit, run_id, discovered, references_read, must_pass_count, vetoes, result, evidence, limitations. A pass means all required behaviors observed and no disqualifier. Report trigger accuracy on negative controls separately.

Use OpenAI's discussion of skill evals as a methodology reference: https://developers.openai.com/blog/eval-skills. No external SDK or model call is required by the package.
