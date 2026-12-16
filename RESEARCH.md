# Research notes: changing a car's system language

State on 2026-12-16. Collected from public pages. Nothing was tested on a car, and not every
link was re-checked by a person. Please report mistakes.
Marks: **official** (maker's own document), **owner** (owner or community report), **seller** (vendor claim).

## Before you start

None of these steps changes the car.

1. Note the model, year and the market it was built for.
2. Note the head unit software version.
3. Check which languages the settings already list.
4. Find out whether ADB works on this exact version.
5. Decide what you want translated: centre screen, cluster, head-up display, voice.
6. Ask the official importer whether factory software in your language exists.

## By platform

| Platform | What exists | Mark | Source |
| --- | --- | --- | --- |
| Zeekr | English and Ukrainian overlays, 001 2024 on OS 5.1.5, test-keys builds only | owner | https://github.com/tlytvyn/Zeekr_001_chinese_translator_app |
| Zeekr | Language change and English cluster, tested on 007 OS 6.7 | owner | https://github.com/maxim-saplin/zee-power-toys |
| Zeekr | Modified maker apps, Chinese to English, 001 and 007; no licence | owner | https://github.com/maxim-saplin/zeekr_apk_mod |
| BYD 2025 | Uzbek interface reported on official cars (Chazor, Song Plus); no activation steps | press | https://www.gazeta.uz/oz/2025/11/22/byd/ |
| GAC GS8 Hybrid | Instrument cluster switched to English through the engineering menu | owner | https://www.drive2.ru/l/707803739506876188/ |
| Tank 300 | China firmware had only Chinese and partial English | owner | https://www.drive2.ru/l/678141664568543039/ |
| Zeekr | Factory Russian on official Uzbek dealer cars (2024) | press | https://www.spot.uz/ru/2024/07/10/zeekr-uzbekistan/ |
| BYD | Hidden Russian option on some UI7 firmware; auto-parking may stop working | owner | https://github.com/AndyShaman/BYDMate |
| BYD | Uzbek interface offered by the official supplier (2023) | press | https://www.autostrada.uz/oficialnye-byd-poluchat-uzbekskuju-proshivku/ |
| Geely EX5 | Russian in export software 1.1.7; not shown to install on China cars | official | https://a-ap.storyblok.com/f/3000753/x/c5d68aee12/ota-update_ex5_aug-25.pdf |
| Geely Monjaro | Re-signed system apps refused; workaround risks boot loop | owner | https://www.drive2.ru/l/720523164894899964/ |
| Li Auto | Russian selectable on an L9 after OTA 8.0; steering-wheel screen stays Chinese | owner | https://www.drive2.ru/l/714109988447997160/ |
| Xiaomi | English built in; seller declines to add Russian | seller | https://russification.ru/brands/xiaomi/ |
| Chery | English built in on a Tiggo 8 Plus | owner | https://www.drive2.ru/l/656211080518836146/ |
| Exeed | Paid Russian flash of an RX 2023 | owner | https://www.drive2.ru/l/693618390241135659/ |
| Changan Deepal S05 | Russian overlays, firmware 3.1.2; no licence, includes maker files and keys | owner | https://github.com/free4fan/deepal-HU-translate |
| Voyah Free | Russian overlays; non-commercial licence | owner | https://github.com/Loncaster/RuVoyah |
| Lexus | Reflash for China and Korea cars | seller | https://www.lexus-navi.ru/ |
| Lexus RX 14 inch | Installation listed at 150,000 RUB, equipment price blank | seller | https://navi-car.ru/catalog/kompleksnaya-rusifikacziya-shtatnoj-magnitoly-i-pribornoj-paneli-lexus-rx-alh10-al30-2024-n-v-s-bolshim-ekranom-14-dyujmov/ |
| Lexus 2026 ES platform | Automotive Grade Linux, not Android | official | https://media.lexus.ca/en/releases/2026/the-next-era-in-multimedia--lexus-interface-sets-a-new-standard.html |

## Tools

| Tool | Use | Licence | Source |
| --- | --- | --- | --- |
| apktool | Decode app resources | Apache-2.0 | https://apktool.org/ |
| AndroidResourceTranslator | Fill missing strings | MIT | https://github.com/duartebarbosadev/AndroidResourceTranslator |
| android-llm-localization | Machine translation with checks | MIT | https://github.com/BharathKmalviya/android-llm-localization |
| treble-rro-creator | Build overlays for generic Android images | MIT | https://github.com/uzbforce/treble-rro-creator |
| multilang | Overlay pipeline for Xiaomi phones | none | https://github.com/AweYuki/multilang |
| geely-adb | ADB helper, tested on one model | MIT | https://github.com/goooxyz/geely-adb |
| pimpmyride, chery-adb-app-install | Install apps on Chery and Exeed | none | https://github.com/dailysergey/pimpmyride |

## Limits that apply everywhere

- ADB is being closed on newer firmware. A car may refuse an overlay signed with the wrong key.
- The instrument cluster and head-up display are often separate systems.
- Updates can remove or break a translation.
- Warranties can exclude software changes.
- Uzbekistan's software law (https://lex.uz/docs/143970) does not clearly allow translating firmware. Not legal advice.

## Not found

- An Uzbek head-unit translation pack or an automotive translation glossary.
- A reversible Russian or Uzbek method for China-market Leapmotor, Haval, Tank, Jetour, Dongfeng or BAIC.
- Xiaomi car overlays.
- A free method for the 2025-2026 Lexus RX.

## Not searched well

Gitee, Coolapk, Zhihu, 4PDA and XDA refused or returned nothing. CSDN, Juejin and 52pojie were
seen only through web search. Projects may be missing.

## Not included on purpose

Unlock codes, password generators, and ways around ADB locks, signature checks or paid licences.
