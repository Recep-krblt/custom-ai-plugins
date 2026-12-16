# Expert Roles Intent Triggers

Route plain Turkish review requests to `expert-roles` subagents (`invoke_subagent`) using `/denetle` scaling and conflict rules without requiring English role names:

- **Mimari / Dosya & Klasör Yapısı / Veritabanı Şeması / Refactor Denetimi** -> `principal-architect` (önce salt-okunur `audit_repo_layout.py` + `git mv` raporu üretir, onay sonrası uygulanır)
- **Güvenlik / Zafiyet / XSS & Şablon / Diff Risk İncelemesi** -> `security-auditor` (`audit_hardcoded.py --strict` + eksik güvenlik testi notu dahil)
- **Hız / Performans / N+1 / Bellek / Kod Sadeleştirme** -> `perf-simplifier` (korunan seam ve kiracı izolasyonuna dokunmadan)
- **Arayüz / Tasarım / Mobil & Masaüstü / WCAG / `DESIGN.md`** -> `design-architect` (`1440px` + `375px`, sunucu açıksa canlı DOM/LCP kanıtıyla)
- **Ölçekleme & Hakemlik:** Küçük diff'te (`<50` satır) yalnız ilgili 1–2 rolü, büyük iş veya `"tam denetim / hepsi baksın"` isteğinde tüm uygun rolleri paralel çalıştır; `P0/P1` öncesi 3 soruluk FP elemesi uygula (kanıtsız teorik notlar *Düşük Güven*'e iner), çakışmalarda `Güvenlik > Mimari Seam > Performans/Kısalık > Görsel Stil` sırasıyla tekilleştirip en üste **İlk 3 Cerrahi Aksiyon** yaz.
- **"Dal kapanış / PR öncesi / Merge öncesi kontrol"** -> Önce tam test paketini çalıştır (`devops-git-cicd`), yeşilse ilgili rolleri paralel denetlet.
- **"Cerrah / Bulguları düzelt / Cerrahi onar"** -> `/cerrah` kapalı-devre akışını çalıştır (`dirty_before` + `suite_before` baz + `file#Lx-Ly` varsa **Coordinate-First** doğrudan paralel `read_file` + `P0/P1` `--in <modül>` ikiz ve `--depth 2` çağıran taraması + bug & valid-control `RED→GREEN` testi + şema/migration ve `375px` mobil UI kilidi + `Scope Guard` + aynı hatada strateji değişimi + `runtime/build/source` kanıt düzeyi + toplu paralel kör `ADDRESSED` onayı; max 3 tur).
