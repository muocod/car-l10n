# Draft contribution: Russian and Uzbek for Zeekr EN/UA

Target: https://github.com/tlytvyn/Zeekr_001_chinese_translator_app (MIT)

Done: the climate, phone, sentry mode, camera and 3D car view apps. Not built or tested on a car. The other apps are not translated.

## Proposed pull request

1. Copy `tr_ru/` and `tr_uz/` into the repository.
2. In `tools/build_overlays.py`, add to `LANGS`:

```python
"ru": {"dir": "tr_ru", "priority": 31, "label": "Russian"},
"uz": {"dir": "tr_uz", "priority": 32, "label": "Uzbek"},
```

3. In `app/src/com/zeekrenglish/MainActivity.java`, add to `LANGS`:

```java
{"ru", "Русский"},
{"uz", "Oʻzbekcha"},
```

4. Run `python3 tools/build_overlays.py` and check that it reports no `PROBLEMS:`. The project asks for this
   before a pull request. It needs the app files from a car, so it has not been done.

The system language stays English, as that project requires. Its overlays are switched off with
"Turn all OFF" or "Remove everything".

## Proposal posted 2026-12-16: https://github.com/tlytvyn/Zeekr_001_chinese_translator_app/issues/1

> I would like to add Russian and Uzbek as extra layers, following your "Adding a new language" steps.
> I have a draft for the climate, phone, sentry mode, camera and 3D car view apps. I do not have a car to test on. Would you accept it, and can you
> or a user build and check it on OS 5.1.5?
