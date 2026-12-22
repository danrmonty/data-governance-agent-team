# Environment binding

The prototype checks one record. It is a test, not production configuration.

It rejects an inlined secret, one store used for both production and non-production, a publication tool held by anyone but the release worker, a critic that can edit an artifact, a detector that can edit an artifact, and an exception grant held by a drafter.

```bash
python3 environment-binding/binding_prototype.py
```

Copy the [templates](../environments/templates/README.md) for a real environment. Fill them there. Do not paste another environment's handles into this example.
