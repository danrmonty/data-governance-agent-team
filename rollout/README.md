# Rollout

Start with the [planning interview](interview.md). Use the [secure deployment contract](secure-deployment.md) before enabling any agent or live tool. The [capability catalog](buildouts.yaml) is a list of candidates. Nothing in it is installed.

```bash
python3 -m rollout.deployment
python3 -m rollout.deployment --chain governance-program
python3 -m rollout.deployment --draft --target inquiry-only
python3 -m rollout.infrastructure --target governance-program
python3 -m rollout.bind --list
python3 -m rollout.bind
```

`deployment` prints one next question from [deployment.yaml](deployment.yaml). `--draft` prints a blank plan and does not write it. `--chain` prints prerequisites for one outcome. `infrastructure` names the first capability in that chain with no evidence id. `bind --list` prints the governance ports. `bind` prints the next question for one named product. The procedure is [Bind one service](bind-service.md).

A skip, a blank, and `FILL` are not evidence. A finished interview is not publication.

The [example checkpoint](deployment.example.yaml) is a partial policy plan. Its next question is the mandate question.

`inquiry-only` does not open a drafting group. `governance-program` does not include certification or regulatory scope. `metric-program` does not include a privacy assessment. `privacy-program` does not certify a metric. `governed-program` is the three programs together. `agent-runtime` is not on that chain. Select it by name. A request to build a pipeline, train a model, grant warehouse access, or sign a legal agreement is not a chain.

A catalog, scanner, quality runner, or observability product is optional. When the requester names one they use or plan to use, bind that one product on one port. A product name is not evidence. This repository does not install the product.

The secure deployment contract requires no particular vendor. Use the environment's existing identity provider, secret manager, network controls, and versioned stores where they can enforce the boundary. Keep live execution and egress off by default, and test denial and recovery with synthetic data before production access.
