# Aura

Aura is an open-source, screenless AI pendant for capturing speech and revisiting conversations. The project combines wearable hardware, embedded firmware, an Android companion, and a FastAPI backend.

## How it works

The pendant captures audio through the microphone on a Seeed Studio XIAO ESP32-S3 Sense and sends it over Bluetooth Low Energy.
The Android companion is intended to relay that audio to the backend, where it can be transcribed, stored, and searched.

The repository includes the Android host, but the Flutter application sources are missing. Building the full companion and testing the complete recording flow requires those sources.

## Getting started

Clone the repository and choose the area you want to work on. Each area has its own prerequisites.

```sh
git clone https://github.com/thesohamdatta/aura.git
cd aura
```

| Area | Where to start |
| --- | --- |
| Firmware | Read the [board guide](firmware/readme.md) and inspect the [capture and transmission code](firmware/src/app.cpp). |
| Backend | Follow the [service setup](backend/README.md). The [module index](backend/INDEX.md) covers transcription, conversations, and storage. |
| Android | Read the [companion status](app/README.md) before working on the [Android host](app/android/). |
| Hardware | Start with the [enclosure guide](hardware/README.md). Pebble P1 is the camera-free consumer design and still needs physical fit checks. |

## Contributing

1. Choose an [open issue](https://github.com/thesohamdatta/aura/issues). For a new feature, describe the change and how you would verify it.
2. Follow the [contributing guide](CONTRIBUTING.md) to fork the repository and create a branch.
3. Test the part you changed. For documentation edits, run `python scripts/docs/check_markdown.py` from the repository root and open the links you changed.
4. Open a pull request against `main`. Include the issue, a summary of the change, and your test results.

A useful first hardware contribution is a fit-check report. Follow the [P1 bench guide](hardware/prototypes/pebble/p1/README.md) and record measurements on the [hardware tracker](https://github.com/thesohamdatta/aura/issues/88).
For a software bug, include the component, steps to reproduce it, and the behavior you observed.

[Repository map](REPO_MAP.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Report a vulnerability](SECURITY.md)

## License

Aura is available under the [MIT License](LICENSE).
