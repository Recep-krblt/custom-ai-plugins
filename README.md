# Custom AI Plugins

**[Türkçe](#türkçe-özet) | [English](#english-overview) | [Kurulum / Installation](#kurulum--installation) | [Lisanslar / Licenses](#lisanslar--licenses)**

Antigravity için hazırlanmış özel eklenti (plugin) koleksiyonudur. Çekirdek MIT yeteneklerinden (`custom-ai-skills`) ayrı olarak; uzman inceleme rolleri, `/denetle` teşhis hakemi, `/cerrah` kapalı-devre onarım katmanı, Türkçe doğal dil tetikleyicileri ve farklı lisanslı 3. parti uyarlama paketlerini temiz lisans sınırlarıyla barındırır.

> Curated Antigravity plugins kept cleanly separate from MIT `custom-ai-skills` so multi-license third-party adaptations (`CC-BY-SA-4.0`, `Apache-2.0`) carry explicit attribution and untouched license terms.

---

## Türkçe Özet

| Eklenti (`dir`) | İçerik | Lisans | Kaynak / Not |
| :--- | :--- | :--- | :--- |
| [`expert-roles`](expert-roles/plugin.json) | **4 Uzman Rol (`v1.4.1`):** Koşullu (`On-Demand`) skill yüklemeli ve tek şemalı (`Re-Audit` destekli) `principal-architect` (`--depth 2` katman/sözleşme kayması, `audit_repo_layout.py`, ADR & Docker/MCP), `security-auditor` (`--strict` XSS, CI/Docker/MCP/çerez, TOCTOU & fail-open kapısı), `perf-simplifier` (seam/kiracı/dinamik-referans korumalı, yük kalibrasyonlu, statik RSC/frontend + backend profilleme) ve `design-architect` (salt-okunur denetim kilitli, `1440px`/`375px`, 4 etkileşim durumu & canlı DOM/LCP)<br>**Orkestrasyon & Cerrahi Onarım:** Tek ön-keşifli (`/denetle`) teşhis hakemi + **`/cerrah`** (`Coordinate-First Fast-Path` ile `file#Lx-Ly` hedeflerine sıfır kör aramayla doğrudan paralel `read_file`, tam `generate_repo_map.py` bağlantısı, `P0/P1` `--in <modül>` ikiz koruması, `dirty_before` kirli ağaç koruması, `suite_before/after`, valid-control `RED→GREEN` + `run_with_timeout.py`, eklemeli migration & `375px` mobil UI kilidi, `runtime/build/source` kanıt düzeyi ve tek dalga kör `ADDRESSED` onayı) + `rules/AGENTS.md`<br>**4 Trail of Bits Skilli:** `modern-cpp`, `modern-python`, `sharp-edges`, `differential-review` | Roller ve tetikçiler özgün; paket `CC-BY-SA-4.0` uyumlu ([LICENSE.CC-BY-SA-4.0](expert-roles/LICENSE.CC-BY-SA-4.0)) | Trail of Bits (`trailofbits/skills`) Antigravity uyarlaması + özel rol tanımları |
| [`open-design-contracts`](open-design-contracts/plugin.json) | `reference-design-contract` yeteneği (`DESIGN.md` 9 bölümlü sözleşme, kontrol listesi, `cal` & `clean` token şablonları) | `Apache-2.0` ([LICENSE.Apache-2.0](open-design-contracts/LICENSE.Apache-2.0)) | `nexu-io/open-design` hafif yerel demeti |

---

## English Overview

| Plugin | Components | License | Attribution |
| :--- | :--- | :--- | :--- |
| [`expert-roles`](expert-roles/plugin.json) | **4 Subagent Roles (`v1.4.1`):** On-demand skill lookup + unified Audit/Re-Audit contracts across `principal-architect` (`--depth 2` contract-drift & cyclic-import checks), `security-auditor` (XSS + CI/Docker/MCP/cookie + TOCTOU/fail-open gates), `perf-simplifier` (load-calibrated, dynamic-ref-safe, static RSC/frontend + backend profiling), `design-architect` (read-only audit tool lock, `1440px`/`375px`, 4 interactive states + live DOM/LCP)<br>**Arbiter & Fixer:** Pre-flight-shared `/denetle` (15-finding noise cap, 3-gate `P0/P1` FP filter, conflict arbitration), **`/cerrah`** (`Coordinate-First Fast-Path` jumping directly to `/denetle` `file#Lx-Ly` ranges with `±25`-line parallel `read_file`, full `generate_repo_map.py` wiring, `P0/P1` `--in` module-scoped variant guard, `dirty_before` WIP guard, `suite_before/after`, hang-safe valid-control TDD, additive migration & `375px` mobile UI guards, batched parallel `ADDRESSED` re-audit), and `rules/AGENTS.md`<br>**4 Hardening Skills:** `modern-cpp`, `modern-python`, `sharp-edges`, `differential-review` | `CC-BY-SA-4.0` ([LICENSE.CC-BY-SA-4.0](expert-roles/LICENSE.CC-BY-SA-4.0)) | Roles authored for Antigravity; security/language skills adapted from `trailofbits/skills` |
| [`open-design-contracts`](open-design-contracts/plugin.json) | `reference-design-contract` skill (`DESIGN.md` contract workflow, `checklist.md`, `cal` / `clean` presets) | `Apache-2.0` ([LICENSE.Apache-2.0](open-design-contracts/LICENSE.Apache-2.0)) | Curated from `nexu-io/open-design` |

---

## Kurulum / Installation

1. Eklenti klasörlerini global eklenti dizininize (`~/.gemini/config/plugins/`) kopyalayın:
   ```bash
   cp -r expert-roles open-design-contracts ~/.gemini/config/plugins/
   ```
2. `expert-roles` içindeki roller (`~/.gemini/config/skills/...` altındaki) temel yeteneklere referans verir; tam verim için [`custom-ai-skills`](https://github.com/Recep-krblt/custom-ai-skills) deposunu da `~/.gemini/config/skills/` altına kurun.
3. Doğrulama için:
   ```bash
   python ~/.gemini/config/skills/skill-and-mcp-tools/scripts/validate_skills.py \
     --plugin ~/.gemini/config/plugins/expert-roles \
     --plugin ~/.gemini/config/plugins/open-design-contracts \
     --check-plugins-root ~/.gemini/config/plugins
   ```
4. Yeni bir sohbet açın veya uygulamayı yeniden başlatın; ardından **`/denetle`** (teşhis), **`/cerrah`** (kapalı-devre cerrahi onarım) veya doğal Türkçe niyet ifadeleriyle (*"güvenliğe bak"*, *"mimariyi incele"*, *"bulguları onar"*) rolleri çağırabilirsiniz. *(Push/PR doğrulaması `.github/workflows/validate.yml` üzerinden otomatik çalışır.)*

---

## Lisanslar / Licenses

- [`expert-roles/`](expert-roles/) içindeki uyarlanmış güvenlik/dil yetenekleri Trail of Bits'ten **`CC-BY-SA-4.0`** altında uyarlanmıştır (orijinal `allowed-tools`, `issue-writer` ve `audit-context-building` çağrıları Antigravity araçlarına dönüştürülmüştür); tam lisans metni [expert-roles/LICENSE.CC-BY-SA-4.0](expert-roles/LICENSE.CC-BY-SA-4.0) dosyasındadır.
- [`open-design-contracts/`](open-design-contracts/) bileşenleri **`Apache-2.0`** lisanslıdır; tam lisans metni [open-design-contracts/LICENSE.Apache-2.0](open-design-contracts/LICENSE.Apache-2.0) dosyasındadır.
- Yerel kullanıcı adları ve makine yolları (`~/.gemini/config/` biçimine çevrilerek) tamamen temizlenmiştir.
