<div align="center">

<img src="media/hero-bg.jpg" alt="传奇3 重制版 Mir3 ReMake 高清实机画面" width="100%" />

# 传奇3 重制版 · Mir3 ReMake

**熟悉的老传三，如今更清晰、更顺畅。**

全新 **C++17 原生 64 位（x64）** 重写的《传奇3（Legend of Mir 3）》现代化客户端  
全面适配 **1.45 / 13魔法 / 16魔法** 经典体系 · 支持 **DD145 / 王者 / 地狱星** 相关服务器插件  
**高清复古双画质一键切换 · 2K / 4K 大屏扩展视野 · 原生内置大补帖 · Win7 / Win10 / Win11 畅玩**

<p>
  <a href="https://cq3remake.app"><img src="https://img.shields.io/badge/官方网站-cq3remake.app-d9b76a?style=for-the-badge&logo=googlechrome&logoColor=11130e" alt="官方网站 cq3remake.app"></a>
  <a href="https://cq3remake.app/download"><img src="https://img.shields.io/badge/下载客户端-Windows_x64-2e7d52?style=for-the-badge&logo=windows&logoColor=white" alt="下载客户端"></a>
  <a href="https://discord.gg/N2AdmjzYf"><img src="https://img.shields.io/badge/Discord-官方交流频道-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord 官方频道"></a>
  <!-- LATEST_VERSION_BADGE:START --><a href="https://cq3remake.app/download"><img src="https://img.shields.io/badge/Latest_Release-v1.0.20-d9b76a?style=for-the-badge" alt="Latest Release v1.0.20"></a><!-- LATEST_VERSION_BADGE:END -->
</p>

<p>
  <img src="https://img.shields.io/badge/Architecture-C%2B%2B17%20%7C%20x64%20%7C%20DirectX%2011-1f2937?style=flat-square" alt="C++17 x64 D3D11">
  <img src="https://img.shields.io/badge/Client%20Adapts-1.45%20%7C%2013魔法%20%7C%2016魔法-374151?style=flat-square" alt="1.45 13魔法 16魔法">
  <img src="https://img.shields.io/badge/Server%20Plugins-DD145%20%7C%20王者%20%7C%20地狱星-374151?style=flat-square" alt="DD145 王者 地狱星">
  <img src="https://img.shields.io/badge/Platform-Win7%2F10%2F11%20%7C%20Android%20(Dev)-1e3a5f?style=flat-square" alt="多端演进">
</p>

**简体中文** · [English](README_EN.md) · [版本更新日志](CHANGELOG.md) · [公益服与插件兼容表](COMPATIBILITY.md) · [多端路线图](ROADMAP.md)

</div>

---

> **仓库说明**：`Mir3 ReMake` 客户端核心程序为**闭源项目**，本仓库不提供核心源码或原始游戏资源包。本仓库作为官方技术宣传与研究阵地，集中公开**项目架构分析、2D 经典网游现代化重制笔记、实机画质对比、公益服适配进展与同步版本日志**。
>
> - **官方网站与最新客户端下载**：[https://cq3remake.app](https://cq3remake.app)（当前最新正式版：<!-- LATEST_VERSION_TEXT:START -->`v1.0.20`（2026-12-10）<!-- LATEST_VERSION_TEXT:END -->）
> - **Discord 官方交流频道**：[https://discord.gg/N2AdmjzYf](https://discord.gg/N2AdmjzYf)
> - **联系邮箱 / 公益服对接**：`lmang5386@gmail.com`

---

## 为什么重制《传奇3》客户端？

二十多年前的原版 32 位《传奇3》（Legend of Mir 3 / 传三）客户端基于古老的 DirectDraw 架构，在现代 Windows 10 / Windows 11、高分屏（2K / 4K）、高刷新率显示器上长期面临**黑屏闪退、DPI 糊屏、视野狭小、外挂泛滥**等顽疾。

`Mir3 ReMake` 不是在旧程序上打补丁或套外壳，而是以 **C++17 + 64 位（x64）+ Direct3D 11 + XAudio2** 从底层彻底重写，致力于让经典 **1.45 / 13魔法 / 16魔法** 怀旧传三在新时代设备上焕发新生：

| 痛点问题 | 传统 32 位老客户端 | 传奇3 重制版（Mir3 ReMake x64） |
| :--- | :--- | :--- |
| **系统兼容性** | 依赖古老 XP/DirectDraw，Win10/11 频繁黑屏、切窗崩溃 | **原生 Win7 / Win10 / Win11 64 位直开**，无须折腾兼容补丁，多开更稳 |
| **外挂治理** | 内存结构二十年不变，市面脱机脚本与老外挂横行 | **全新 64 位底层重写，市面传统外挂天然彻底失效**，还原公平环境 |
| **画质与视野** | 固定 800×600 / 1024×768 拉伸发糊，大屏体验差 | **经典原画 ⇄ 高清复古一键切换**，支持 **1080p / 2K / 4K 大屏扩展视野** |
| **手感与帧率** | 老引擎卡顿掉帧，高刷屏易撕裂 | **高刷新率丝滑渲染，同时严格保留老版 1.45 走路、出刀、施法节奏** |
| **辅助与安全** | 网上乱找外部大补帖/外挂易带木马、冲突闪退 | **原生内置经典大补帖**（`Home` 键呼出），纯净安全，按角色自动保存配置 |
| **未来演进** | 永久停留在老旧 Windows 桌面端 | **同一套核心架构向 Android / iOS 多端演进**，电脑手机体验一致 |

---

## 实机画质与界面展示

### 1. 经典原画 vs 高清复古（实机对比）

保留原版人物比例、美术色调与技能辨识度，拒绝破坏情怀的“换皮魔改”，让每一块地砖、每一瓶药水与每一个数字在 2K/4K 屏下清晰锐利：

| 经典原版画面（Original） | 高清重制画面（HD Remaster） |
| :---: | :---: |
| <img src="media/cmp-map-orig.jpg" alt="传奇3 毒蛇山谷 经典原画" width="420" /> | <img src="media/cmp-map-hd.jpg" alt="传奇3 毒蛇山谷 高清重制画质" width="420" /> |
| *毒蛇山谷 · 经典原版* | *毒蛇山谷 · 高清复古重制* |
| <img src="media/cmp-bag-orig.jpg" alt="传奇3 包裹界面 经典原画" width="320" /> | <img src="media/cmp-bag-hd.jpg" alt="传奇3 包裹界面 高清重制画质" width="320" /> |
| *包裹与图标 · 经典原版* | *包裹与图标 · 高清锐化（高 DPI 清晰可读）* |

> **✨ 体验互动拖拽对比**：前往官网 **[cq3remake.app/graphics](https://cq3remake.app/graphics)** 可直接左右拖动滑块实时对比原版与高清细节。

### 2. 大屏高清场景 & 原生自带经典大补帖

| 200% DPI 高清宽屏视野 | 原生内置大补帖（按 `Home` 键随时开关） |
| :---: | :---: |
| <img src="media/hd-scene-200dpi.jpg" alt="传奇3 重制版 大屏高清扩展视野" width="420" /> | <img src="media/assist-common-ui.jpg" alt="传奇3 重制版 内置大补帖 常用页" width="420" /> |
| <img src="media/assist-graphics-ui.jpg" alt="传奇3 重制版 内置大补帖 图形设置页" width="420" /> | <img src="media/assist-protection-ui.jpg" alt="传奇3 重制版 内置大补帖 保护设置页" width="420" /> |

---

## 当前支持的公益服与版本适配范围

我们推出 **「传奇3 公益服无偿协助计划」**：凡加入计划的经典怀旧公益服，均可获得**免费客户端适配与技术协助**。

### 当前已接入支持的经典公益服

| 公益服名称 | GM / 团队 | 适配状态 | 说明 |
| :--- | :--- | :---: | :--- |
| **怀念传三** | 芳草 GM | ✅ 已支持 | 已完成适配上线，支持高清双画质、大屏扩展视野与内置大补帖 |
| **永恒服** | 老鬼 GM | ✅ 已支持 | 已完成适配上线，多线路同端直连畅玩 |
| **梦想服** | 老鬼 GM | ✅ 已支持 | 与永恒、逍遥同端一键选区切换 |
| **逍遥服** | 老鬼 GM | ✅ 已支持 | 怀旧公益服，防外挂纯净流畅体验 |
| **怀念永恒** | 老墨 | ✅ 已支持 | 已完成适配上线，支持 Win7/10/11 64 位免折腾直连 |
| **更多公益服** | 持续接入中 | 🚀 免费招募 | 欢迎公益服服主通过 [Issue 申请](../../issues/new?template=server_cooperation.yml) 或 [Discord](https://discord.gg/N2AdmjzYf) 免费对接 |

### 服务器插件与客户端版本适配矩阵

- **支持的服务器插件版本**：**`DD145`**、**`王者`**、**`地狱星`** 及相关衍生 1.45 插件体系
- **主要面向客户端适配**：**`13魔法`**、**`16魔法`**、经典 **`1.45`** 客户端完整适配

> 查看完整适配明细、差异项与接入流程，请阅读：[COMPATIBILITY.md（公益服与插件兼容说明）](COMPATIBILITY.md)。

---

## 深度技术分析专栏（Architecture & Engineering Notes）

本仓库持续连载《传奇3 重制版》在底层重写、渲染管线、寻路算法、辅助架构与多端演进中的实战复盘（不含敏感实现与核心源码，专注通用工程方法论）：

| 编号 | 技术分析文章 | 核心看点 |
| :---: | :--- | :--- |
| 01 | [二十年老网游重生记：为什么用 C++17 x64 + D3D11 从头重写](docs/01-why-x64-rewrite.md) | 32 位 DirectDraw 时代瓶颈剖析、64 位重构架构分层、为何天然免疫传统外挂 |
| 02 | [高清复古不“毁童年”：双画质管线与 2K/4K 大屏扩展视野设计](docs/02-hd-retro-graphics.md) | 原画与高清同帧锚点对齐、宽屏视野扩展边界治理、高 DPI 文本清晰度方案 |
| 03 | [高刷屏丝滑但手感不变：渲染帧率与经典 1.45 动作节奏解耦](docs/03-high-fps-classic-feel.md) | 144Hz/240Hz 下如何避免“鬼畜加速”、走跑出刀衔接与服务端权威同步 |
| 04 | [经典 2D 斜视角地图寻路进化：八向少转向 A* 与动态绕障实践](docs/04-isometric-pathfinding.md) | 方向感知三元组代价 `(距离, 转向, 动作数)`、两格/三格跑跨度规划与实测数据 |
| 05 | [把“大补帖”做进客户端原生：告别 DLL 注入的辅助系统架构](docs/05-builtin-assist-design.md) | 外部注入隐患 vs 原生状态驱动架构、按角色配置持久化与安全行为边界 |
| 06 | [多端演进与多体系兼容：PC/移动端同源及 13/16 魔法与插件适配](docs/06-cross-platform-and-plugins.md) | 共享核心层 + SDL3/SDL_GPU 跨端路径，以及 DD145 / 王者 / 地狱星差异解耦思路 |

---

## 版本同步与多端路线图

- **版本同步机制**：本仓库的 [CHANGELOG.md](CHANGELOG.md) 与官网 **[cq3remake.app/download](https://cq3remake.app/download)** 保持同步更新（支持通过 [scripts/sync_changelog.py](scripts/sync_changelog.py) 一键拉取最新官网版本日志）。
- **多端路线图**：Windows x64 桌面端已正式发布并持续迭代，**Android 手机端**正在全力推进真机联服与双指横屏触控适配，后续规划支持 iOS。详情见 [ROADMAP.md](ROADMAP.md)。

<div align="center">
  <img src="media/android-game.jpg" alt="传奇3 重制版 Android 横屏触控界面预览" width="600" />
  <br />
  <sub>Android 安卓横屏双指触控演示预览（左手摇杆跑图 · 右手锁定与技能拖瞄）</sub>
</div>

---

## 官方网站与社区入口

| 渠道 | 链接 | 用途 |
| :--- | :--- | :--- |
| **官方网站** | [https://cq3remake.app](https://cq3remake.app) | 项目全景介绍、高清画质互动对比、最新正式版启动器下载 |
| **客户端下载页** | [https://cq3remake.app/download](https://cq3remake.app/download) | 获取最新版 `cq3_launcher.exe` 及完整历史版本记录 |
| **Discord 官方频道** | [https://discord.gg/N2AdmjzYf](https://discord.gg/N2AdmjzYf) | 玩家交流、新版通知、BUG 实时反馈与公益服服主直连 |
| **公益服支持计划** | [https://cq3remake.app/servers](https://cq3remake.app/servers) | 查看已适配公益服列表与无偿适配合作说明 |
| **联系邮箱** | `lmang5386@gmail.com` | 公益服接入咨询、技术合作与正式反馈 |

---

<details>
<summary><strong>📌 相关检索关键词（Keywords / Search Index）</strong></summary>

`传奇3` · `传奇3重制版` · `传三` · `老传三` · `传奇3客户端` · `传奇3高清重制` · `传奇3 64位客户端` · `传奇3 1.45` · `传奇3 13魔法` · `传奇3 16魔法` · `光通传奇3` · `传奇3大补帖` · `传奇3内置辅助` · `传奇3 Win10 Win11` · `传奇3公益服` · `传奇3怀旧服` · `DD145` · `王者插件` · `地狱星插件` · `怀念传三` · `芳草怀念传三` · `老鬼永恒` · `梦想服` · `逍遥服` · `老墨怀念永恒` · `传奇3安卓版` · `传奇3手机端` · `Mir3` · `Legend of Mir 3` · `Mir3 Remake` · `Mir3 HD` · `Mir3 1.45 Client` · `Mir3 x64` · `C++17 D3D11 2D MMORPG`

</details>
