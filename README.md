# car-l10n

Open Russian and Uzbek translations for Android car head units.

Status: early draft. Tested only on a sample file, not on any car or real app.
No vehicle is supported yet.

Research on what is possible per car: [RESEARCH.md](RESEARCH.md). Undo steps: [ROLLBACK.md](ROLLBACK.md).

## What it does

- `extract` lists the Chinese strings of an app in a CSV and fills known terms from `glossary.csv`.
- `check` finds missing translations, broken placeholders and strings that changed between versions.
- `build` writes `values-ru` and `values-uz` resource files.

It does not sign, package or install anything. Those steps depend on the car.

## Use

You need Python 3.9 or newer, and [apktool](https://apktool.org/) to decode an app you took from your own car.

```
apktool d Settings.apk -o work/settings
python l10n.py extract work/settings/res work/settings.csv --glossary glossary.csv
python l10n.py check   work/settings/res work/settings.csv
python l10n.py build   work/settings/res work/settings.csv work/overlay
```

Run the tests:

```
python -m unittest discover -s tests
```

## Limits

- Only plain `<string>` entries. Plurals, arrays, text with markup and text built into code or images are not handled.
- Android shows `values-ru` or `values-uz` only if the system language can be set to Russian or Uzbek. Many China-market units do not offer that.
- A car may refuse an overlay that is not signed with the right key. This project does not work around that.
- The instrument cluster and head-up display are often separate from the centre screen.

## Safety

A wrong change to a head unit can leave you with a boot loop or a dark screen.
Read [ROLLBACK.md](ROLLBACK.md) first, never work on a moving car.
You use this at your own risk, and it may affect your warranty.

## Licence

MIT. Car makers' names belong to their owners. This project is not affiliated with any of them.
