# Environment binding

The prototype checks one record. It is a test, not production configuration.

It rejects an inlined secret, one store used for both production and non-production, a publication tool held by anyone but the release worker, a critic that can edit an artifact, a detector that can edit an artifact, and an exception grant held by a drafter. It also rejects a catalog handle that is the artifact store, a product name with no handle, a catalog that can write artifacts, a scan that can relabel data, and a quality result that can close a gap.

```bash
python3 environment-binding/binding_prototype.py
```

Copy the [templates](../environments/templates/README.md) for a real environment. Fill them there. Do not paste another environment's handles into this example.

These checks do not prove that a runtime enforces the binding. Apply the [secure deployment contract](../rollout/secure-deployment.md) to test actual identities, tool permissions, network destinations, approval replay, and the independent disable path.

```bash
python3 environment-binding/security_contract.py
```

The security contract adds executable probes for owner and caller authentication, environment, immutable artifact revision, action, expiry, concurrent decision replay, the kill switch, and transitive metric dependency attacks. It is an in-memory contract, not a network service or a claim that the deployed store is atomic. Its tests run in `tests/test_security.py`.
