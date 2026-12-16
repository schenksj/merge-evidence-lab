# 2 · What Moderne can explain

This is a documentation review. Product versions, enabled features, access boundaries and index freshness must be checked in the target deployment. The [Code Genome Project](https://codegenomeproject.org/) describes a public open-source index, navigation and a recipe catalog. Treat the public corpus as a source of examples and upstream context. Only an authorized enterprise inventory can establish which private revisions are covered. Never send private symbols, queries or results to a public endpoint.

## Four different kinds of explanation

| Question | Documented capability | Evidence worth retaining | Remaining uncertainty |
|---|---|---|---|
| Where does this name occur? | Literal, regex and structural search | File, range, query dialect and matched text or restricted pointer | Text may refer to a different type |
| Which code uses this symbol? | Type-attributed references, calls, declarations and inheritance | Declaring type, overload, repository, revision and attribution status | Dynamic dispatch, reflection and generated clients can hide usage |
| Why this dependency? | Dependency search and match notes can show the compiled version | Module, source set, resolved coordinate, build identity and dependency path from build tooling | Packaging, runtime overrides and deployed versions can differ |
| Why this edit? | Recipe run, diff and structured data tables | Exact recipe artifact and options, before/after facts, failures, affected files | A transformation history cannot prove behavioral equivalence |

The [Lossless Semantic Tree description](https://docs.moderne.io/user-documentation/recipes/authoring-recipes/concepts/lossless-semantic-trees.md) explains how type attribution disambiguates similarly named methods and how formatting is preserved. This helps constrain changes and reduces review noise. Accuracy still depends on build inputs, language support and successful parsing. The [Code Search reference](https://docs.moderne.io/user-documentation/agent-tools/code-search.md) explicitly describes Java as having the most complete attribution for these filters. Validate each additional language separately.

## A reproducible investigation

Use a synthetic library called Calendar and an internal client called Billing. These illustrative query strings follow the documented syntax. They have not been run against a tenant.

| Query | Evidence sought |
|---|---|
| `dependency:org.example:calendar:1.4.x` | Modules compiled against a release in this line |
| `sym:org.example.Calendar.format` | Declaration of the method |
| `call:org.example.Calendar.format(java.lang.String)` | Calls to the selected overload, including supported subtype relationships |
| `ref:org.example.Calendar` | Written type uses such as fields and casts |
| `implements:org.example.DateRenderer` | Implementations that might supply alternative behavior |

1. Take an independent inventory snapshot from build and deployment records. Record repository IDs, exact commits, modules, generated sources, source sets, supported variants and owning teams. Include expected repositories invisible to the service account as explicit coverage gaps.
2. Record the search engine version, dialect, organization filters and build mapping. Run broad dependency and narrow symbol queries. Keep match notes. A written type reference and a call describe different things. Bare `ref:` can omit an expression whose type is implicit.
3. Union the matches with declared dependents, observed routes, client registries and owner attestations. Deduplicate by consumer artifact and version. Retain the reason for every inclusion. Review mismatches in both directions. A compile-time edge might be test-only, while a production client might access a service only over HTTP.
4. Pin the proposed integration tree and rebuild it separately. Compare resolved trees, packages and consumer outcomes against the baseline. Attach source pointers to restricted records. Redact code in the summary given to the agent.
5. Have the verifier reconcile expected and observed sets. A timeout, incomplete page, missing build, unsupported language, stale result or ambiguous branch makes coverage unknown. An empty match list is never sufficient grounds for approval.

### The revision trap

The search reference says an index covers one branch per repository. In the documented query dialect, `branch:` and `rev:` are parsed, warned about and dropped. A query containing a commit string can therefore look precise while selecting another snapshot. Validate the underlying index build against a trusted checkout manifest. When that mapping is unavailable, retain matches as leads and independently rebuild at the required revision. A current timestamp cannot repair a mismatched commit.

### How an agent would consume this

The [Platform guide](https://docs.moderne.io/user-documentation/moderne-platform/getting-started/code-search.md) covers interactive exploration. The [MCP overview](https://docs.moderne.io/user-documentation/agent-tools/mcp/overview.md) describes a local server operating on checked-out repositories, including indexed text and structural tools and semantic tools such as `find_methods` and `find_types`. A local working set may be a subset of the estate. Expose read-only operations to a discovery worker. Keep recipe execution and publication in separate jobs. Check which tools are actually enabled.

[Data tables](https://docs.moderne.io/user-documentation/moderne-platform/getting-started/data-tables.md) capture structured attributes or inferences. Use the table schema and run ID alongside the diff. Where supported, SQL search can join match rows to other evidence. Avoid filtering away failed builds or stale rows before counting coverage. Preserve an explicit exclusions table.

## Proposed adapter contract

This is a normalized internal record, not a vendor API payload. Store one row per matched consumer plus a separate manifest for every attempted build, including those with zero hits.

```json
{
  "run": "inventory-42",
  "query": "call:org.example.Calendar.format(java.lang.String)",
  "consumer": "billing",
  "sourceSet": "main",
  "revisionRef": "manifest-42/billing",
  "buildRef": "build-817",
  "location": "Invoice.java:81",
  "attribution": "resolved",
  "reason": "calls selected overload",
  "requiredCheck": "invoice-blank-date"
}
```

The adapter must resolve each reference to immutable evidence. Compare the covered revision set with the independent manifest, check pagination and parse failures, then request consumer jobs. Never derive the expected population from the same rows used to demonstrate coverage.

## Questions for a vendor workshop

- Can the deployment export an immutable repository-to-commit map, per-source-set failures, unresolved type counts and omissions due to access limits? Demonstrate with an intentionally unbuilt benign module.
- Can a temporary merge candidate be indexed in isolation without displacing the default branch? What is the cost and refresh latency?
- Which dependency match notes survive automated export? How are test scopes, shaded packages and generated code represented?
- Can read and write tools be independently constrained and audited? Which query strings, snippets and model inputs cross the private boundary?
- Can recipe artifacts and configuration be pinned and replayed? How are schema changes and partial results reported?

Until verified, budget for an independent build adapter and make the private index advisory.
