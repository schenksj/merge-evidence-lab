# 5 · Verification playbooks

Start with the same questions across workloads. What is the approved outcome? Which upstream inputs could change it? Which downstream users or records could be harmed? How would we know they received the candidate? Who can restore the previous behavior?

## Internal libraries

**Example.** Calendar embeds DateCore. Billing and Reports load Calendar. A narrowly approved pin should leave every externally observable formatting rule unchanged.

- **Upstream.** Resolve the complete graph for each supported runtime and build variant. Compare direct and transitive coordinates, content digests, provenance, licenses and packaged contents. An unexpected second upgrade or a new minimum runtime requires review. For a pre-existing remediation ticket, attach independent confirmation that the approved correction is present in the distributed artifact.
- **Local.** Compare exported signatures, binary linkage, serialized forms and error behavior. Java tools such as Revapi or japicmp can help compare APIs. Run preserved behavioral examples for empty values, dates at month boundaries, locales and time zones. A method can retain its signature while returning a different result.
- **Downstream.** Compile each in-scope consumer against the candidate. Also run previously compiled clients where binary compatibility is promised. Prove the candidate is actually loaded. Run the owners’ pinned fixtures, including invoice rendering and report grouping. Check supported versions, not only default branches.
- **Recovery.** Publish to a temporary internal registry, promote by immutable digest and rehearse consumer re-pinning. If a release is immutable, publish a corrected version and coordinate uptake. Do not rely on deleting an existing release.
- **Stop.** Unknown public consumers, unresolved build variants, changed contracts or any new transitive delta outside the ticket.

## APIs and services

**Example.** An internal orders service changes its client dependency. Its upstream provider supplies inventory. Its downstream clients include checkout and a nightly reconciliation job.

- **Upstream.** Test the new client against supported provider versions. Compare request shape, timeouts and retry behavior using controlled fixtures. Ensure retries cannot duplicate a committed business operation.
- **Local.** Check OpenAPI or protobuf differences and preserved behavior. An unchanged schema can still mask a different default, pagination order, absent-versus-null distinction, rounding rule or error mapping. Run synthetic transactions against isolated state.
- **Downstream.** Combine client registries, gateway observations, SDK dependencies and consumer-driven contracts. Replay redacted requests with side effects redirected to test doubles. Exercise old clients against the new server and the reverse during rolling upgrades. Sparse monthly traffic needs explicit scheduled fixtures.
- **Recovery.** Compare a small candidate cohort to a stable control on errors, latency, duplicate orders and business totals. Require a minimum sample size and stop if telemetry is missing. Route traffic back before rollback if persistent state remains compatible.
- **Stop.** Changes to identity, authorization, money movement, externally visible contract semantics or storage migration. Use owner review until a separately validated policy exists.

## Standalone applications

**Example.** A desktop reporting tool upgrades a rendering library.

- **Upstream.** Verify packaged native libraries, runtime support and target OS variants. Test the distributed installer, not just the development build.
- **Local.** Exercise clean install, in-place upgrade, startup, import and export using a known document corpus. Compare page count, text, accessibility and approved rendering tolerances. Verify preserved user preferences.
- **Downstream.** Open generated files in supported readers. Check existing automation relying on CLI exit codes, file names and output encoding. Unknown extensions and customer plugins warrant review.
- **Recovery.** Rehearse reinstalling the prior signed package with existing user data. Pilot on a managed cohort. Do not permit unattended changes to persistent user formats without tested reverse compatibility.

## Data pipelines

**Example.** A date parsing change appears harmless until records near midnight move into a different accounting day.

- **Upstream.** Pin input snapshots, schema versions, partitions, watermarks and timezone rules. Include late, repeated and out-of-order events. Check source quality independently of the candidate.
- **Local.** Shadow-run both versions into separate sinks with matching logical clocks. Compare keys, null distributions, sums by partition, unmatched joins, rejected rows and lineage. A matching global total can conceal offsetting partition errors. Replay the same batch twice to check idempotency.
- **Downstream.** Validate warehouse views, BI reports and downstream feature calculations. Reconcile business totals at the grain owners consume. For a one-to-one transform, every input key should be accounted for exactly once across output and explicitly rejected rows. Define different invariants for joins and aggregations.
- **Recovery.** Keep the old output and checkpoints. Rehearse switching a view back and replaying from a clean boundary. Block outbound side effects during shadow runs. A Git revert cannot retract consumed records.
- **Stop.** Backfills, destructive writes, irreversible schema changes, new retention behavior and unexplained reconciliation drift.

## Worked disposition

| Observation for Calendar | Action | Reason |
|---|---|---|
| Pin is still 1.4.2 and all other evidence is intact | Request the authorized pin correction | Narrow and reproducible |
| Pin reads 1.4.3 but the build still resolves 1.4.2 | Owner review | A constraint outside the allowed edit may dominate |
| Billing passes against a cached older Calendar | Hold | Candidate behavior is unknown |
| Billing renders an epoch date for blank input | Owner review | Changing the consumer would expand scope |
| Reports is absent from the search results | Hold pending independent reconciliation | Coverage is incomplete |
| Target version, contracts, recovery and both consumers verified on the exact group | Eligible for the modeled policy | Release remains a separate decision |

Specify acceptance criteria before generating patches. Publish the scope of any tolerance, expected variance, source of truth and approving owner. An agent may suggest new checks for a future policy version. It may not weaken the current one.
