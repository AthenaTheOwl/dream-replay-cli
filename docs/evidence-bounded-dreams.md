# A dream candidate needs reproducible trace evidence

A weekly replay can turn a single agent's confident summary into a lasting memory
rule. If the summary was wrong, the next run inherits the mistake. The useful
boundary is the candidate plus its source trace, the exact proposed change, and a
check capable of rejecting it. Keep those together through review.

Start with the committed portfolio sample and run the documented `run` command
into a scratch output directory. Preserve the source log and generated index.
For each candidate, a reviewer should answer three concrete questions: which
observed events justify this change (the failure event behind a test candidate,
the repeated values or kind bigrams behind a memory or skill candidate, the
referencing events behind a spec amendment), which existing behavior could it
break, and what result would cause us to reject it? A missing source is a reason
to request evidence, not an invitation to write a more persuasive rationale.

For a candidate memory such as "retry a failed write," include a counterexample:
the first attempt might have succeeded while its acknowledgement was lost. A safe
candidate might instead say to inspect the target or use an idempotency key before
repeating an effect. Test it against both a genuine failed write and an uncertain
outcome. The replay runner proposes text; it cannot infer the service's retry
contract from a completion sentence.

Keep the replay input fixed while comparing the old and candidate behavior.
Record wall time, extra reads, retries and accepted results alongside token use.
A shorter memory can force the agent to reconstruct facts it previously retained,
so token count alone is an incomplete adoption criterion. This is an experiment
to run on the portfolio, not a measured efficiency claim about this CLI.

Record the model and harness before promoting a skill across runtimes. In the
December 1 Freehand preprint, its authors report that their harness beat the
first-party harnesses in all 11 frontier-model settings they tested. The
first-party harnesses won the lower-tier comparison. A reviewer considering a
new default can replay the same task on each model the rule would govern and
keep the change local if the result reverses. The paper supplies a reason to
run that check. Only the local trace supplies evidence for a candidate in this
CLI. [Freehand, version 1](https://arxiv.org/abs/2612.02442v1)

The human promotion boundary in
[DEC-001](../decisions/DEC-001-promotion-gate-rules.md) remains in force. A
reviewer may also track a candidate in the separate `review-queue` tool, but a
verdict or file publication there is not a promotion: DEC-001 still requires a
`git mv` into the real ledger plus a new `decisions/DEC-NNN-<slug>.md` record.
No file in this example authorizes memory writes, automatic skill installation
or external posting. After a prompt, source or tool change, preserve the old
candidate and assess whether its checks still apply.

This procedure applies the reviewer question raised by
[Audit Without Verification](https://arxiv.org/abs/2609.07680).
It adds a review protocol around this deterministic CLI; it does not implement a
controller that enforces the protocol automatically.
