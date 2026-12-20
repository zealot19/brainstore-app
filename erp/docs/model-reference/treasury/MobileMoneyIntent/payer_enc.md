# treasury.MobileMoneyIntent.payer_enc

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Encrypted payer telephone number needed for verified provider matching; excluded from portability bundles.

**Model context:** Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.

## Definition

- Display label: **payer enc**.
- Django type: `BinaryField`.
- Model attribute: `payer_enc`; stored value attribute: `payer_enc`.
- Database column: `payer_enc` in `treasury_mobilemoneyintent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

**Credential/security material:** this reference describes the field, never stored secret values. Use the authentication/encryption/worker service rather than exposing or manually substituting its contents.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L302).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L59).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L81).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
payer_enc=models.BinaryField(editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
