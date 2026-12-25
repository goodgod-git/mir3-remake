<div align="center">

<img src="media/hero-bg.jpg" alt="Mir3 ReMake HD Screenshot" width="100%" />

# Mir3 ReMake (Legend of Mir 3 · x64 Modern Client)

**The classic Legend of Mir 3 you remember — now sharper, smoother, and built natively for modern hardware.**

A ground-up **C++17 / x64 / DirectX 11** client rewrite for **Legend of Mir 3 (1.45 / 13-Magic / 16-Magic)**  
Compatible with **DD145**, **King (王者)**, and **Hellstar (地狱星)** server plugin ecosystems  
**Instant Classic ⇄ HD Toggle · 2K / 4K Extended Field of View · Built-in Assist Panel · Win7 / Win10 / Win11 x64**

<p>
  <a href="https://cq3remake.app"><img src="https://img.shields.io/badge/Official_Website-cq3remake.app-d9b76a?style=for-the-badge&logo=googlechrome&logoColor=11130e" alt="Official Website"></a>
  <a href="https://cq3remake.app/download"><img src="https://img.shields.io/badge/Download-Windows_x64-2e7d52?style=for-the-badge&logo=windows&logoColor=white" alt="Download"></a>
  <a href="https://discord.gg/N2AdmjzYf"><img src="https://img.shields.io/badge/Discord-Join_Community-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord"></a>
  <!-- LATEST_VERSION_BADGE:START --><a href="https://cq3remake.app/download"><img src="https://img.shields.io/badge/Latest_Release-v1.0.33-d9b76a?style=for-the-badge" alt="Latest Release v1.0.33"></a><!-- LATEST_VERSION_BADGE:END -->
</p>

[简体中文](README.md) · **English** · [Changelog](CHANGELOG.md) · [Compatibility Matrix](COMPATIBILITY.md) · [Roadmap](ROADMAP.md)

</div>

---

> **About This Repository**: `Mir3 ReMake` is a **closed-source** client rewrite. This repository hosts **engineering write-ups, architecture analyses, HD vs. Classic visual comparisons, server compatibility tracking, and synchronized release notes** — no proprietary source code or copyrighted original game assets are distributed here.
>
> - **Official Website & Downloads**: [https://cq3remake.app](https://cq3remake.app) (Latest Release: <!-- LATEST_VERSION_TEXT_EN:START -->`v1.0.33` (2026-12-25)<!-- LATEST_VERSION_TEXT_EN:END -->)
> - **Discord Community**: [https://discord.gg/N2AdmjzYf](https://discord.gg/N2AdmjzYf)
> - **Contact**: `lmang5386@gmail.com`

---

## Key Highlights

- **Native 64-bit (x64) Rewrite in C++17 & Direct3D 11**: Replaces the 20-year-old 32-bit DirectDraw executable. Launches cleanly on Windows 7 / 10 / 11 (x64) without compatibility hacks, and renders legacy memory-injected cheats naturally obsolete.
- **Retro-Faithful Dual Graphics (Classic ⇄ HD) & Widescreen FOV**: Preserves iconic proportions, color tone, and spell silhouettes while dramatically improving clarity on 1080p, 2K, and 4K displays with expanded viewport support.
- **High-Refresh Smoothness with Authentic 1.45 Combat Feel**: Decouples rendering frame rate from authoritative movement, swing, and cast cadence so 144Hz/240Hz monitors feel silky smooth without breaking classic gameplay timing.
- **Built-in Assist System (No Third-Party DLL Injection)**: Classic quality-of-life tools integrated natively inside the client (`Home` key toggle, per-character profile persistence).
- **Broad Classic Ecosystem Support**: Tailored for **1.45**, **13-Magic (13魔法)**, and **16-Magic (16魔法)** clients across **DD145**, **King (王者)**, and **Hellstar (地狱星)** server plugins.
- **Cross-Platform Evolution**: Shared C++17 gameplay/protocol core targeting Windows PC today and **Android / iOS** next.

---

## Visual Comparison (Classic vs. HD Remaster)

| Classic Original | HD Remaster (Mir3 ReMake) |
| :---: | :---: |
| <img src="media/cmp-map-orig.jpg" alt="Mir3 Classic Map" width="420" /> | <img src="media/cmp-map-hd.jpg" alt="Mir3 HD Remaster Map" width="420" /> |
| <img src="media/cmp-bag-orig.jpg" alt="Mir3 Classic Inventory" width="320" /> | <img src="media/cmp-bag-hd.jpg" alt="Mir3 HD Remaster Inventory" width="320" /> |

👉 Try the interactive before/after slider on our website: **[cq3remake.app/graphics](https://cq3remake.app/graphics)**

---

## Supported Community / Non-Profit Servers & Plugins

We provide **free client adaptation** for classic non-profit Legend of Mir 3 servers:

- **Supported Servers**: 芳草·怀念传三, 老鬼·永恒 / 梦想 / 逍遥, 老墨·怀念永恒, and more joining continuously.
- **Supported Server Plugins**: `DD145`, `王者 (King)`, `地狱星 (Hellstar)` and related 1.45 plugin builds.
- **Supported Client Generations**: `1.45`, `13-Magic (13魔法)`, `16-Magic (16魔法)`.

See [COMPATIBILITY.md](COMPATIBILITY.md) for the full compatibility matrix and free onboarding guide.

---

## Technical Analysis Articles (Chinese)

1. [Why Rewrite a 20-Year-Old MMORPG Client in C++17 x64 + D3D11](docs/01-why-x64-rewrite.md)
2. [HD Retro Graphics Pipeline & 2K/4K Extended Field of View](docs/02-hd-retro-graphics.md)
3. [Decoupling High Refresh Rate Rendering from Classic 1.45 Combat Timing](docs/03-high-fps-classic-feel.md)
4. [Turn-Minimizing 8-Direction A* Pathfinding for Isometric 2D Tile Maps](docs/04-isometric-pathfinding.md)
5. [Native In-Client Assist Architecture vs. Legacy DLL Injection](docs/05-builtin-assist-design.md)
6. [Cross-Platform Core (PC / Android) & Multi-Plugin (DD145 / King / Hellstar) Adaptation](docs/06-cross-platform-and-plugins.md)

---

## Links & Community

- **Official Website**: [https://cq3remake.app](https://cq3remake.app)
- **Download Center**: [https://cq3remake.app/download](https://cq3remake.app/download)
- **Discord Server**: [https://discord.gg/N2AdmjzYf](https://discord.gg/N2AdmjzYf)
- **Email**: `lmang5386@gmail.com`

---

<details>
<summary><strong>Keywords / Topics</strong></summary>

`Legend of Mir 3` · `Mir3` · `Mir3 Remake` · `Mir3 HD` · `Mir3 1.45` · `Mir3 Client` · `Mir3 x64` · `Mir3 DirectX 11` · `CQ3` · `Chuanqi 3` · `DD145` · `13 Magic` · `16 Magic` · `Retro 2D MMORPG` · `Game Client Rewrite` · `Isometric A* Pathfinding` · `Cross-platform C++17 Game Client`

</details>
