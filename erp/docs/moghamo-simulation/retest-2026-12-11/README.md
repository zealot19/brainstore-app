# MOGHAMO — remaining role-onboarding gap retest

11 December 2026. **MOG-01 is resolved in the tested existing-profile completion workflow. No product code fixes were made during this test.**

The last retest left existing COMPTABLE and CHEF D'AGENCE profiles incomplete because template creation preserved existing profiles without offering a way to complete their rights. The current app now shows missing permissions and lets an administrator add them without replacing the profiles.

## Browser results

The test used a separate copy of the prior MOGHAMO database, migrated to the current app schema. The accountant and branch manager were assigned the original, incomplete named profiles through the user editor. Both remained normal users.

1. Logged in as `comptable`: accounting operations returned **403**, reproducing the original failure.
2. Logged in as `manager.douala`: vehicle documents returned **403** with the incomplete branch-manager profile.
3. Logged in as `it.admin`: opened **Profiles → Profile templates**. Both existing profiles showed **39 missing permissions**, with enabled completion checkboxes.
4. Selected both profiles and submitted **Créer / compléter les profils cochés**. Reopening the screen showed both as **à jour**, with completion disabled because no permissions were missing.
5. Logged in as the accountant again: accounting operations returned **200**, the new-entry editor opened, and payroll payment preparation returned **200**. Profile administration remained **403**.
6. Logged in as the branch manager again: vehicle documents returned **200** and the four existing vehicle documents were visible.

| Existing profile | Before | Added | After | Removed | Still missing |
|---|---:|---:|---:|---:|---:|
| COMPTABLE | 4 | 39 | 43 | 0 | 0 |
| CHEF D'AGENCE | 15 | 39 | 54 | 0 | 0 |

The branch-manager profile has more grants than the standard template because its existing permissions outside the template were retained. Counts alone were not used to establish preservation: the audit compares the full permission sets.

## Independent verification

The read-only closing audit confirms:

- Original profile IDs were retained; no duplicate profiles were created.
- Every original permission was preserved, including custom branch-manager grants outside its template.
- Accountant branch assignments remain DLA and YDE; manager assignment remains DLA only.
- Neither account became a superuser or gained profile-administration rights.
- The accountant can prepare payroll payments but does **not** have `HRPAYROLL.paiements.validate`.
- The branch manager did **not** gain `BOOKING.portee.all_branches`.

The existing MOGHAMO regression suite and IAM tests were run against the current source snapshot:

```text
python -m pytest apps/ui/tests/test_moghamo_regressions.py apps/iam/tests \
  --junitxml=../regression-results.xml

30 passed in 174.88s
```

This includes the regression for completing an existing accountant profile while retaining custom permissions and refusing a repeat completion when already up to date. All **601** frozen source files were unchanged at closing, and the corresponding live source files still matched the tested snapshot.

## Scope and operational caveat

This follow-up closes the remaining role-onboarding finding. The six other original findings were browser-tested on [7 December](../retest-2026-12-07/README.md); this follow-up reran their available MOGHAMO automated regressions but did not repeat the entire company simulation or every browser journey against the broader current app changes.

Completion remains an explicit administrative action. Deploying code does not automatically broaden existing profiles. An administrator must review the missing grants, complete the intended profiles and verify user/branch assignments. The completion action was exercised only in the isolated test database; normal business data and historical test instances were not changed.

No financial documents or postings were created during this role-access retest. The accountant's entry editor was opened and closed without saving. This test does not certify every new module feature, PostgreSQL concurrency, external integrations or deployment readiness.

The test instance is [localhost:8769](http://127.0.0.1:8769/). Synthetic accounts retain the test-only password `MoghamoTest2026!`.

## Evidence

- [Browser login and case observations](browser-results.json)
- [Permission preservation, role boundaries and source verification](verification.json)
- [Original incomplete profiles](profiles-before.json)
- [Automated test results](regression-results.xml)
- [Tested source fingerprints](source-manifest.json)
- [Before: accountant denied](01-before-accountant-denied.png)
- [Complete existing profiles](02-complete-existing-profiles.png)
- [Profiles up to date](03-profiles-up-to-date.png)
- [After: accountant access restored](04-accountant-access-restored.png)
- [After: branch-manager document access restored](05-manager-access-restored.png)
