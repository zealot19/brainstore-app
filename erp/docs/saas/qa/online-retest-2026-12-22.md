# Brainstore online QA retest — 22 December 2026

The reported eight defects have fixes on the implementation branch. Source checkpoint `a048265` follows the reported baseline `b643c3a`. The running preview also contains the pre-existing uncommitted worktree changes. This retest covers the local French QA preview at http://127.0.0.1:8794 with Chrome and SQLite. It is ready for independent QA retest. Production release approval remains outstanding.

| Defect | Fix and observed result |
|---|---|
| DEF-01 · Company form errors | The company database lacked the current user schema. Stopped the QA web process, verified its private backup and SQLite integrity, and applied the supported company migration. Chrome showed form feedback on blank and unknown-user login, and the normal confirmation on reset for an unknown address. The existing owner reached the company after password and MFA. A fresh assistance grant opened the company and was revoked after testing. A regression test covers revocation when a consumed grant fails during local setup. |
| DEF-02 · Provisioning queue | Started the QA provisioning worker. The original MOGHAMO job reached READY on its first attempt; its login URL returned 200. A job queued over two minutes now asks the operator to check the worker. The queue-delay warning was tested independently of the live queue. |
| DEF-03 · Error feedback | An incorrect export password shows a field error and creates no job. The platform 404 provides a French return link in Chrome. The production-mode 500 handler was exercised directly and returned a French 500 page with a scoped link. |
| DEF-04 · Labels and time | French status and phase labels replace raw codes in the console, identical state/phase labels display once, and requested modules use product names. Export capture timestamps now use the same timezone formatting as the export list. Verified READY and completed export screens in Chrome. |
| DEF-05 · Private page caching | SaaS responses carry private, no-store and a baseline CSP covering object sources, base URLs and framing. Verified the headers on the authenticated platform dashboard. In the tested Chrome session, logout followed by Back did not reopen the private company directory. |
| DEF-06 · Duplicate agency code | Submitting an existing SIEGE code shows the duplicate message on the code field. |
| DEF-07 · Company web address | The creation form labels the value as the web-address identifier and gives an example company URL path. |
| DEF-08 · Console usability | Switched the authenticated console to English and back to French. The company login heading displays the company name. Chrome measured both viewport width and document width at 482 px on the export list. |

The password, MFA, CSRF, licence and support checks remain in place. The private Desktop QA folder contains the access details separately. The retest did not migrate the original application database. SQLite QA evidence does not qualify the proposed VPS Docker deployment.

A clean archive of commit `a048265` passed all 93 selected provisioning, handover, support, export, company administration and language tests.
