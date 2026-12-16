# Contributing

Send translations and test reports.

## Translations

Put them in `translations/<maker>-<model>-<software version>/<app>.csv` with the columns `name,ru,uz`.
Delete the `source` column before sending: the original text belongs to the maker.
Uzbek is written in Latin script.

## Test reports

Add a row to `compatibility.csv`. Report only what you tried yourself.
Status is one of `verified`, `partial`, `failed`.
Before reporting `verified`, check parking sensors, cameras, climate controls and cluster warnings,
and confirm that you can undo the change.

## Not accepted

- App or firmware files from a car maker
- Signing keys
- Unlock codes, password generators, or ways around signature or licence checks
- Code copied from projects without a licence
- VIN, plate or account details
