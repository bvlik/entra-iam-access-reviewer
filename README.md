<div align="center">

# 🪪 entra-iam-access-reviewer

**Read-only access review for Microsoft Entra ID.**
Authenticates with a least-privilege app registration and reviews identity hygiene: stale (inactive) accounts, external guests, and privileged role assignments — with severity and guidance.

[![CI](https://github.com/bvlik/entra-iam-access-reviewer/actions/workflows/ci.yml/badge.svg)](https://github.com/bvlik/entra-iam-access-reviewer/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.10+-0A1929?style=for-the-badge&logo=python&logoColor=12ABDB)
![Microsoft Graph](https://img.shields.io/badge/Microsoft_Graph-API-0A1929?style=for-the-badge&logo=microsoft&logoColor=12ABDB)
![Read--only](https://img.shields.io/badge/Mode-Read--only-0070AD?style=for-the-badge)

</div>

---

## Why

Access reviews are core IAM hygiene: dormant accounts, forgotten guests and an over-broad set of admins are
exactly how lateral movement and privilege escalation start. This tool gives a fast, **read-only** snapshot —
a companion to [`saas-access-review`](https://github.com/bvlik/saas-access-review) and
[`m365-security-audit`](https://github.com/bvlik/m365-security-audit).

> ⚠️ **Read-only.** Only `GET` calls to Microsoft Graph. Never modifies the tenant.

## Checks (v0)

| ID | Check | Severity |
|----|-------|----------|
| `STALE-USERS` | Enabled accounts inactive > 90 days | Medium |
| `GUEST-USERS` | External guest accounts to review | Medium |
| `PRIV-ROLES` | Privileged role assignments / too many Global Admins | High |

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env   # fill TENANT_ID / CLIENT_ID / CLIENT_SECRET
python -m entrareview --format console,json
```

### Required Graph application permissions (read-only)
`User.Read.All` · `AuditLog.Read.All` (sign-in activity) · `Directory.Read.All` · `RoleManagement.Read.Directory`

## Roadmap
- [ ] Stale guests (invited but never accepted)
- [ ] Group membership sprawl & ownerless groups
- [ ] Role assignments via PIM (eligible vs active)
- [ ] CSV / HTML access-review export
