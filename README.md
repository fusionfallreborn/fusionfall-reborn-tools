# fusionfall-reborn-tools (`v1.7.2`)

[![PyPI Package](https://img.shields.io/pypi/v/fusionfall-reborn-tools?label=PyPI%20%28Python%29)](https://pypi.org/project/fusionfall-reborn-tools/)
[![npm Package](https://img.shields.io/npm/v/fusionfall-reborn-tools?label=npm%20%28Node.js%29)](https://www.npmjs.com/package/fusionfall-reborn-tools)
[![MIT License](https://img.shields.io/badge/license-MIT-green)](https://github.com/fusionfallreborn/fusionfall-reborn-tools/blob/main/npm/LICENSE)

Official MIT open-source command-line **SHA-256 release verifier, UI layout validator (`ff-ui-layout`), and XDT Nano patch checker** for the **FusionFall Reborn** project (**[https://fusionfallreborn.com/](https://fusionfallreborn.com/)** · **[github.com/fusionfallreborn/fusionfall-reborn](https://github.com/fusionfallreborn/fusionfall-reborn)**).

## Paired Official Package Registries

| Ecosystem | Registry Package | Install / Run Command |
| :--- | :--- | :--- |
| **Python (`PyPI`)** | [pypi.org/project/fusionfall-reborn-tools](https://pypi.org/project/fusionfall-reborn-tools/) | `pip install fusionfall-reborn-tools` |
| **Node.js (`npm`)** | [npmjs.com/package/fusionfall-reborn-tools](https://www.npmjs.com/package/fusionfall-reborn-tools) | `npx fusionfall-reborn-tools --manifest` |
| **Source Code (`GitHub`)** | [github.com/fusionfallreborn/fusionfall-reborn-tools](https://github.com/fusionfallreborn/fusionfall-reborn-tools) | MIT License (`v1.7.2`) |

## Official FusionFall Reborn & Play FusionFall Endpoints

- **Official FusionFall Reborn Website:** [https://fusionfallreborn.com/](https://fusionfallreborn.com/)
- **What Is FusionFall Reborn? (Architecture & Open-Source Overview):** [https://fusionfallreborn.com/what-is-fusionfall-reborn/](https://fusionfallreborn.com/what-is-fusionfall-reborn/)
- **Download Windows `v1.7.1` (`814 MB`, Zero Login Required):** [https://fusionfallreborn.com/download/](https://fusionfallreborn.com/download/)
- **5 Live Browser Modding Editors (`/editors/`):** [https://fusionfallreborn.com/editors/](https://fusionfallreborn.com/editors/)
- **Browser SHA-256 Checksum Verifier (Zero File Upload):** [https://fusionfallreborn.com/tools/verify-download/](https://fusionfallreborn.com/tools/verify-download/)
- **How to Spot a Fake Site (`/official/`):** [https://fusionfallreborn.com/official/](https://fusionfallreborn.com/official/)
- **Play FusionFall Online Free (Live Multiplayer WebGL2 Browser & PC Server):** [https://fusionfall.org/play-fusionfall/](https://fusionfall.org/play-fusionfall/)
- **GitHub Engineering & Safety Wiki:** [https://github.com/fusionfallreborn/fusionfall-reborn/wiki](https://github.com/fusionfallreborn/fusionfall-reborn/wiki)
- **GitHub Pages Technical Docs:** [https://fusionfallreborn.github.io/](https://fusionfallreborn.github.io/)

## Quick Usage

### Python (`pip install fusionfall-reborn-tools`)
```bash
fusionfall-reborn-verify --manifest
fusionfall-reborn-verify --verify FusionFall-Reborn-December-v1.7.1-win64.zip
fusionfall-reborn-verify --validate-ui world-hud-patched.json
```

### Node.js (`npx fusionfall-reborn-tools`)
```bash
npx fusionfall-reborn-tools --manifest
npx fusionfall-reborn-tools --verify FusionFall-Reborn-December-v1.7.1-win64.zip
npx fusionfall-reborn-tools --validate-ui world-hud-patched.json
```

## Published `v1.7.1` Checksums (`3fd65f5e756a`)

```text
5bb059f84da3b01c5565d5debc6a6424ad0b42521b9dd0e8405a8089bafd60c9  FusionFall-Reborn-December-v1.7.1-win64.zip (814,176,298 bytes)
31ad458e4d8d04164652574f4cbf9cf05e3e661975110e58585bbdcd1b035f32  FusionFall Reborn.exe
82c81879c7632d7f6fc4db300fc178fcabfb81ccc30ab2b219a5c4c75e6e74ef  resources/game/server/fusion.exe
```
