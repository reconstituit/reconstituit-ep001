# CLAUDE.md: Reconstituit ep. 001 (Ciorogârla)

Regulile canalului: `reconstituit-core/CLAUDE.md` și `docs/adr/`. Aici: harta episodului.

| Ce | Unde |
|---|---|
| Fapte (sursa de adevăr) | `research/ep001-fapte.md` |
| Textul rostit | `reconstituit-core/voices/ep001/lines.json`, dialoguri `dialog.json` |
| Planurile și timpii | `video/tl.py` (rulează `python3 video/tl.py` = verificare: ≤ 5 s, fără repetări, % realist) |
| Grafica, efectele, randarea | `video/gfx.py`, `video/fx.py`, `video/render.py` (`stills <dir> [id]` pentru probe locale) |
| Sunetul | `video/mix.py` → `renders:audio/ep001.m4a` |
| Imagini, clipuri, adâncime, machetă | `renders:img, clips, clips_hd, depth, depth_gpt, site`; imaginile ChatGPT în `images/gpt` (au prioritate) |
| Randare completă | workflow `randare`, input `tag` → Release |
| YouTube | `episodes/publish/`, miniaturi `thumbnails/`, surse `episodes/surse-imagini.md` |

Dialogurile sunt inventate după faptele din dosar. Eticheta „Dialog reconstituit” nu se scoate.
