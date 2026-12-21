<div align="center">

<img src="docs/assets/brand/aura-ascii-gold.png" alt="Aura" width="360"/>

**A screenless, open-source pendant for revisiting conversations.**

<img src="docs/assets/concepts/hero%20image%202.png" alt="Mint-green Aura pendant worn on a cord over a black shirt" width="640"/>

*Aura wearable concept, shown at chest height.*

</div>

## From microphone to memory

Aura uses the microphone on the Seeed Studio XIAO ESP32-S3 Sense to capture audio.
The firmware sends that audio over Bluetooth Low Energy. The FastAPI backend provides transcription, conversation storage, and memory retrieval.

The Android companion is under development. Its role is to relay audio and let the wearer revisit conversations.
See the [app status](app/README.md) for what is available in this checkout.

## Consumer enclosure

Pebble P1 is the camera-free enclosure design for the consumer version. Physical fit still needs a bench check.
The [hardware guide](hardware/prototypes/pebble/p1/README.md) includes the assembly, printable parts, and unpowered fit checks.

## Explore the project

| Area | Entry point |
| --- | --- |
| Firmware | [Board setup and flashing](firmware/readme.md) |
| Backend | [Service setup](backend/README.md) |
| Android | [Companion app status](app/README.md) |
| Hardware | [Enclosure revisions and build files](hardware/README.md) |

[Repository map](REPO_MAP.md) · [Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Security](SECURITY.md) · [MIT license](LICENSE)
