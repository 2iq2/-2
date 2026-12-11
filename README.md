# CLAYKO STATION

An Android PlayStation 2 emulator project with a modern interface inspired by the original PS2 system menu.

## Current status

**Milestone 0.1.0 — Android shell and UI foundation**

Included:
- Native Android project using Kotlin and Jetpack Compose.
- PS2-inspired dark blue visual identity.
- Initial game-file picker (ISO/CHD selection UI).
- BIOS file picker UI.
- GitHub Actions workflow planned for debug APK builds.

Not included yet:
- The PS2 emulation core is not integrated.
- Selecting a game or BIOS does not start emulation in this milestone.
- No compatibility or performance claim is made for any device.

## Build

Requirements: JDK 17, Android SDK 35, Gradle 8.9.

Run:

```bash
gradle assembleDebug
```

APK output: `app/build/outputs/apk/debug/app-debug.apk`

## Emulator core and licensing

The intended next step is integration of the upstream ARMSX2 / PCSX2-derived Android core. The upstream project is GPL-3.0; any integration must preserve applicable GPL-3.0 and third-party notices and provide corresponding source as required. CLAYKO STATION is an independent project and is not affiliated with Sony or PlayStation.

A legally obtained PS2 BIOS dump and game images are expected to be supplied by the user. BIOS and game files must not be committed to this repository.

## Target device

Initial target: Android ARM64 devices, including Honor Pad 8. Actual compatibility and performance must be verified on-device after the emulation core is integrated.
