# Rollback

Read this before installing anything. These are standard Android commands that have
not been tested on any car. A head unit may block some or all of them.

## Before installing

1. Confirm that ADB works, and that it still works after a restart. If not, stop.
2. Record the starting state:

```
adb shell getprop ro.build.display.id > before-version.txt
adb shell cmd overlay list > before-overlays.txt
adb shell settings get system system_locales > before-language.txt
```

3. Use only overlays. Never replace or delete a system app or file.
4. Install one overlay at a time, and write down its package name.
5. Try the undo steps below once, right away, while the car still works.
   If `cmd overlay` is not available, uninstall and do not continue.

## Undo

```
adb shell cmd overlay disable <overlay.package.name>
adb uninstall <overlay.package.name>
adb reboot
```

Then set the old language in the car's settings and compare
`adb shell cmd overlay list` with `before-overlays.txt`.

## If something is wrong

| Problem | First step |
| --- | --- |
| Wrong or clipped text | Disable the overlay |
| A screen or app crashes | Disable and uninstall the overlay, restart |
| Parking, camera, climate or cluster warnings behave differently | Do not drive on it. Undo, then check again |
| Boot loop or dark screen, ADB still answers | Uninstall the overlay, restart |
| Boot loop or dark screen, no ADB | Stop. Contact the dealer or a service centre |

There is no guaranteed recovery without ADB. A factory reset may not remove the
problem and can turn ADB off, so do not use it as your plan.

## Updates

Disable overlays before a software update. Afterwards, run `check` against the new
app version before enabling them again.
