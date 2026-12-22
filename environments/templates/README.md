# Environment templates

Copy this directory for one environment. Replace each `FILL`. A blank is not ready.

| File | Writer | What it records |
| --- | --- | --- |
| `01-identity.yaml` | Program owner | Environment id, both owners, sponsor |
| `02-stores.yaml` | Program owner, from the platform provider | Secret handles for the artifact store, the evidence store, and the blackboard. Production and non-production artifact stores differ |
| `03-guardrails.yaml` | Program owner | Who holds publication, whether the critic can edit, whether the detector can edit, who may grant an exception |
| `04-parameters.yaml` | Program owner | Optional catalog, lineage, scan, quality, observability, GRC, semantic-layer, consent, ticket, and calendar handles. `none` means this environment has no such product. `planned://` plus a product name holds the dependent tool |

Use `secret://` handles. Do not paste a password, a key, or another environment's store. A catalog handle is not an artifact-store handle. Bind one named product with [Bind one service](../../rollout/bind-service.md).

```bash
python3 environments/templates/check_templates.py --dir environments/templates
```

The blank directory exits 2. That rejection is expected here. A filled copy exits 0 only when no `FILL` remains. Run [the binding prototype](../../environment-binding/README.md) against the filled record before anyone treats it as configuration.
