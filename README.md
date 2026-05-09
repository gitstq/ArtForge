<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/Dependencies-0-brightgreen.svg" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Tests-74%20Passed-success.svg" alt="Tests">
</p>

[简体中文](#) | [繁體中文](#繁體中文) | [English](#english)

---

# 简体中文

## 🎉 项目介绍

**ArtForge** 是一款轻量级终端 ASCII Art 智能生成引擎，采用纯 Python 3.8+ 编写，零外部依赖。

受 GitHub 上流行的创意工具（如 jaaz）启发，我们打造了一款终端原生版本 —— 快速、美观、无需安装。所有代码从零自主开发，100% 原创实现。

```
    _                  _       ____  _        _   ____            _
   / \   _ __  _ __   | |     / ___|| |_ __ _| | / ___| _   _ ___| |_ ___ _ __
  / _ \ | '_ \| '_ \  | |     \___ \| __/ _` | | \___ \| | | / __| __/ _ \ '__|
 / ___ \| |_) | |_) | | |____ ___) | || (_| | |  ___) | |_| \__ \ ||  __/ |
/_/   \_\ .__/| .__/  |_____|____/ \__\__,_|_| |____/ \__, |___/\__\___|_|
        |_|   |_|                                     |___/
```

## ✨ 核心特性

- 🖋️ **9 款内置字体** — Standard、Banner、Slant、Block、Shadow、Speed、Star、Mini、Bubble，风格各异，满足不同场景
- 🌈 **丰富的色彩渲染** — 支持 ANSI 256 色、真彩色（True Color）、彩虹渐变、自定义颜色名称与 Hex 色值
- 🖼️ **图片转 ASCII** — 原生支持 BMP/PPM 格式，可选 Pillow 支持更多图片格式
- 📤 **多格式导出** — 终端直接输出、HTML 网页、SVG 矢量图、纯文本，一键导出
- 🎨 **装饰边框** — 5 种边框风格：圆角（round）、方角（square）、双线（double）、星号（star）、虚线（dash）
- 📁 **画廊系统** — 保存、加载、搜索、标签管理，轻松管理你的 ASCII Art 作品集
- 🚀 **零依赖** — 纯 Python 标准库实现，无需安装任何第三方包
- ⚡ **全功能 CLI** — 完善的命令行工具，支持文本转换、图片转换、字体预览、画廊管理等
- 🧪 **充分测试** — 74 个单元测试，100% 通过率，代码质量有保障

## 🚀 快速开始

### 环境要求

- Python 3.8 或更高版本
- 无需任何第三方依赖

### 安装方式

```bash
# 方式一：从源码安装
git clone https://github.com/gitstq/ArtForge.git
cd ArtForge
pip install -e .

# 方式二：直接运行（无需安装）
cd ArtForge
PYTHONPATH=src python -m artforge text "Hello" --font banner
```

### 验证安装

```bash
artforge --version
# ArtForge v1.0.0

artforge text "Hi" --font mini
#  /\  \  /
# |==|  \/
# |==|   |
```

## 📖 详细使用指南

### 文本转 ASCII Art

使用 `text` 命令将任意文本转换为 ASCII 艺术字：

```bash
# 使用 Banner 字体
artforge text "ArtForge" --font banner

# 使用 Slant 字体
artforge text "Hello" --font slant

# 使用 Mini 字体（紧凑风格）
artforge text "Hi" --font mini
```

Mini 字体输出示例：

```
 /\  \  /
|==|  \/
|==|   |
```

### 查看可用字体

```bash
artforge list
```

输出：

```
  Available Fonts (9):

  Name         Display Name        Size       Chars
  ------------ ------------------ ---------- ----------
  standard     Standard            6x6        36
  banner       Banner              7x8        36
  slant        Slant               6x7        36
  block        Block               7x7        36
  shadow       Shadow              6x8        36
  speed        Speed               5x6        36
  star         Star                7x7        36
  mini         Mini                3x5        36
  bubble       Bubble              5x6        36
```

### 彩虹渐变模式

为 ASCII Art 添加炫酷的彩虹渐变效果：

```bash
artforge text "Hello" --rainbow
```

### 自定义颜色

支持颜色名称和 Hex 色值：

```bash
# 使用颜色名称
artforge text "ArtForge" --color red

# 使用 Hex 色值
artforge text "ArtForge" --color "#ff6600"
```

### 边框装饰

为 ASCII Art 添加装饰性边框：

```bash
# 圆角边框
artforge text "Hi" --font mini --border round

# 双线边框
artforge text "Hello" --font standard --border double

# 可用边框样式：round, square, double, star, dash
```

圆角边框示例：

```
  ╭──────────╮
  │ /\  \  / │
  │|==|  \/  │
  │|==|   |  │
  ╰──────────╯
```

### 导出为 HTML

```bash
# 先生成 ASCII Art 并保存
artforge text "Hello" -o art.txt

# 导出为 HTML（深色背景，绿色文字）
artforge export art.txt --format html

# 自定义颜色
artforge export art.txt --format html --color "#00ff00" --bg-color "#1a1a2e"
```

### 导出为 SVG

```bash
artforge text "Hello" -o art.txt
artforge export art.txt --format svg --color "#00ff00" --bg-color "#0d1117"
```

### 预览所有字体

一键预览所有字体的效果：

```bash
# 预览所有字体
artforge preview --text "Hi"

# 预览指定字体
artforge preview --text "Hello" --font banner
```

### 图片转 ASCII

将图片文件转换为 ASCII Art：

```bash
# 基本用法（默认宽度 80 字符）
artforge image photo.bmp --width 80

# 指定高度
artforge image photo.bmp --width 100 --height 40

# 使用不同字符集
artforge image photo.bmp --charset detailed

# 可用字符集：standard, detailed, blocks, binary, minimal
```

> **提示**：原生支持 BMP 和 PPM 格式。安装 Pillow 后可支持 JPG、PNG 等更多格式。

### 画廊管理

保存和管理你的 ASCII Art 作品：

```bash
# 保存作品到画廊
echo "art" | artforge gallery save myart --tags cool

# 从文件保存
artforge gallery save myart --input art.txt --tags cool awesome

# 列出所有作品
artforge gallery list

# 加载作品
artforge gallery load myart

# 按标签搜索
artforge gallery search cool

# 删除作品
artforge gallery delete myart
```

## 💡 设计思路与迭代规划

### 设计理念

ArtForge 的核心设计理念是 **「轻量即正义」**：

- **零依赖**：仅使用 Python 标准库，不引入任何第三方包，确保在任何 Python 3.8+ 环境中都能直接运行
- **终端原生**：专为终端环境设计，所有输出都针对等宽字体优化
- **模块化架构**：字体、渲染器、转换器、工具模块各自独立，易于扩展和维护
- **渐进式功能**：核心功能开箱即用，高级功能按需使用

### 架构概览

```
artforge/
├── cli.py              # 命令行入口
├── converters/         # 转换器（文本、图片）
│   ├── text_converter.py
│   └── image_converter.py
├── fonts/              # 字体引擎
│   ├── base_font.py    # 字体基类
│   ├── registry.py     # 字体注册中心
│   └── *.py            # 9 款内置字体
├── renderers/          # 渲染器
│   ├── color.py        # ANSI 颜色渲染
│   ├── html.py         # HTML 导出
│   └── svg.py          # SVG 导出
└── utils/              # 工具模块
    ├── gallery.py      # 画廊系统
    ├── file_utils.py   # 文件操作
    └── terminal.py     # 终端工具
```

### 迭代规划

- [x] v1.0 — 基础文本转 ASCII、9 款字体、ANSI 颜色、CLI 工具
- [x] v1.0 — 图片转 ASCII（BMP/PPM 原生支持）
- [x] v1.0 — HTML/SVG 导出
- [x] v1.0 — 装饰边框系统
- [x] v1.0 — 画廊管理系统
- [ ] v1.1 — 更多字体（计划新增：Thin、Thick、Digital、Graffiti）
- [ ] v1.1 — 动画效果（打字机效果、波浪动画）
- [ ] v1.2 — Web 在线编辑器
- [ ] v1.2 — 更多图片格式原生支持（PNG、JPEG）
- [ ] v2.0 — 插件系统，支持社区字体和渲染器扩展

## 📦 打包与部署指南

### 使用 pip 安装

```bash
# 从 GitHub 直接安装
pip install git+https://github.com/gitstq/ArtForge.git

# 升级到最新版本
pip install --upgrade git+https://github.com/gitstq/ArtForge.git
```

### 使用 pipx 安装（推荐）

pipx 可以创建隔离的虚拟环境，避免与其他包冲突：

```bash
# 安装 pipx（如果尚未安装）
pip install pipx

# 使用 pipx 安装 ArtForge
pipx install git+https://github.com/gitstq/ArtForge.git

# 升级
pipx upgrade ArtForge
```

### 从源码构建

```bash
git clone https://github.com/gitstq/ArtForge.git
cd ArtForge

# 安装为可编辑模式（开发推荐）
pip install -e .

# 或构建分发包
pip install build
python -m build
# 生成的文件在 dist/ 目录下
```

> **注意**：ArtForge 无需任何 C 编译器或构建工具，纯 Python 即可完成安装。

## 🤝 贡献指南

我们欢迎并感谢所有形式的贡献！无论是提交 Bug、改进文档还是添加新功能。

### 贡献流程

1. **Fork** 本仓库
2. 创建特性分支：`git checkout -b feature/your-feature-name`
3. 提交更改（请遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范）：
   - `feat: 新增 XXX 功能`
   - `fix: 修复 XXX 问题`
   - `docs: 更新 XXX 文档`
   - `refactor: 重构 XXX 模块`
   - `test: 新增 XXX 测试`
4. 推送分支：`git push origin feature/your-feature-name`
5. 提交 **Pull Request**

### 开发环境搭建

```bash
git clone https://github.com/gitstq/ArtForge.git
cd ArtForge
pip install -e .

# 运行测试
python -m pytest tests/ -v
```

### 代码规范

- 遵循 PEP 8 编码规范
- 所有新功能需附带对应的单元测试
- 提交信息使用 Conventional Commits 格式

## 📄 开源协议说明

本项目基于 **MIT License** 开源。

```
MIT License

Copyright (c) 2025 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

这意味着你可以自由地使用、复制、修改、合并、发布、分发、再授权和/或销售本软件，唯一的要求是保留版权声明和许可声明。

---

# 繁體中文

## 🎉 專案介紹

**ArtForge** 是一款輕量級終端 ASCII Art 智慧生成引擎，採用純 Python 3.8+ 編寫，零外部依賴。

受 GitHub 上熱門的創意工具（如 jaaz）啟發，我們打造了一款終端原生版本 —— 快速、美觀、無需安裝。所有程式碼從零自主開發，100% 原創實作。

```
    _                  _       ____  _        _   ____            _
   / \   _ __  _ __   | |     / ___|| |_ __ _| | / ___| _   _ ___| |_ ___ _ __
  / _ \ | '_ \| '_ \  | |     \___ \| __/ _` | | \___ \| | | / __| __/ _ \ '__|
 / ___ \| |_) | |_) | | |____ ___) | || (_| | |  ___) | |_| \__ \ ||  __/ |
/_/   \_\ .__/| .__/  |_____|____/ \__\__,_|_| |____/ \__, |___/\__\___|_|
        |_|   |_|                                     |___/
```

## ✨ 核心特性

- 🖋️ **9 款內建字型** — Standard、Banner、Slant、Block、Shadow、Speed、Star、Mini、Bubble，風格各異，滿足不同場景
- 🌈 **豐富的色彩渲染** — 支援 ANSI 256 色、真彩色（True Color）、彩虹漸層、自訂顏色名稱與 Hex 色值
- 🖼️ **圖片轉 ASCII** — 原生支援 BMP/PPM 格式，可選 Pillow 支援更多圖片格式
- 📤 **多格式匯出** — 終端直接輸出、HTML 網頁、SVG 向量圖、純文字，一鍵匯出
- 🎨 **裝飾邊框** — 5 種邊框風格：圓角（round）、方角（square）、雙線（double）、星號（star）、虛線（dash）
- 📁 **圖庫系統** — 儲存、載入、搜尋、標籤管理，輕鬆管理你的 ASCII Art 作品集
- 🚀 **零依賴** — 純 Python 標準函式庫實作，無需安裝任何第三方套件
- ⚡ **全功能 CLI** — 完善的命令列工具，支援文字轉換、圖片轉換、字型預覽、圖庫管理等
- 🧪 **充分測試** — 74 個單元測試，100% 通過率，程式碼品質有保障

## 🚀 快速開始

### 環境需求

- Python 3.8 或更高版本
- 無需任何第三方依賴

### 安裝方式

```bash
# 方式一：從原始碼安裝
git clone https://github.com/gitstq/ArtForge.git
cd ArtForge
pip install -e .

# 方式二：直接執行（無需安裝）
cd ArtForge
PYTHONPATH=src python -m artforge text "Hello" --font banner
```

### 驗證安裝

```bash
artforge --version
# ArtForge v1.0.0

artforge text "Hi" --font mini
#  /\  \  /
# |==|  \/
# |==|   |
```

## 📖 詳細使用指南

### 文字轉 ASCII Art

使用 `text` 指令將任意文字轉換為 ASCII 藝術字：

```bash
# 使用 Banner 字型
artforge text "ArtForge" --font banner

# 使用 Slant 字型
artforge text "Hello" --font slant

# 使用 Mini 字型（緊湊風格）
artforge text "Hi" --font mini
```

Mini 字型輸出範例：

```
 /\  \  /
|==|  \/
|==|   |
```

### 查看可用字型

```bash
artforge list
```

輸出：

```
  Available Fonts (9):

  Name         Display Name        Size       Chars
  ------------ ------------------ ---------- ----------
  standard     Standard            6x6        36
  banner       Banner              7x8        36
  slant        Slant               6x7        36
  block        Block               7x7        36
  shadow       Shadow              6x8        36
  speed        Speed               5x6        36
  star         Star                7x7        36
  mini         Mini                3x5        36
  bubble       Bubble              5x6        36
```

### 彩虹漸層模式

為 ASCII Art 加入炫酷的彩虹漸層效果：

```bash
artforge text "Hello" --rainbow
```

### 自訂顏色

支援顏色名稱和 Hex 色值：

```bash
# 使用顏色名稱
artforge text "ArtForge" --color red

# 使用 Hex 色值
artforge text "ArtForge" --color "#ff6600"
```

### 邊框裝飾

為 ASCII Art 加入裝飾性邊框：

```bash
# 圓角邊框
artforge text "Hi" --font mini --border round

# 雙線邊框
artforge text "Hello" --font standard --border double

# 可用邊框樣式：round, square, double, star, dash
```

圓角邊框範例：

```
  ╭──────────╮
  │ /\  \  / │
  │|==|  \/  │
  │|==|   |  │
  ╰──────────╯
```

### 匯出為 HTML

```bash
# 先生成 ASCII Art 並儲存
artforge text "Hello" -o art.txt

# 匯出為 HTML（深色背景，綠色文字）
artforge export art.txt --format html

# 自訂顏色
artforge export art.txt --format html --color "#00ff00" --bg-color "#1a1a2e"
```

### 匯出為 SVG

```bash
artforge text "Hello" -o art.txt
artforge export art.txt --format svg --color "#00ff00" --bg-color "#0d1117"
```

### 預覽所有字型

一鍵預覽所有字型的效果：

```bash
# 預覽所有字型
artforge preview --text "Hi"

# 預覽指定字型
artforge preview --text "Hello" --font banner
```

### 圖片轉 ASCII

將圖片檔案轉換為 ASCII Art：

```bash
# 基本用法（預設寬度 80 字元）
artforge image photo.bmp --width 80

# 指定高度
artforge image photo.bmp --width 100 --height 40

# 使用不同字元集
artforge image photo.bmp --charset detailed

# 可用字元集：standard, detailed, blocks, binary, minimal
```

> **提示**：原生支援 BMP 和 PPM 格式。安裝 Pillow 後可支援 JPG、PNG 等更多格式。

### 圖庫管理

儲存和管理你的 ASCII Art 作品：

```bash
# 儲存作品到圖庫
echo "art" | artforge gallery save myart --tags cool

# 從檔案儲存
artforge gallery save myart --input art.txt --tags cool awesome

# 列出所有作品
artforge gallery list

# 載入作品
artforge gallery load myart

# 按標籤搜尋
artforge gallery search cool

# 刪除作品
artforge gallery delete myart
```

## 💡 設計思路與迭代規劃

### 設計理念

ArtForge 的核心設計理念是 **「輕量即正義」**：

- **零依賴**：僅使用 Python 標準函式庫，不引入任何第三方套件，確保在任何 Python 3.8+ 環境中都能直接執行
- **終端原生**：專為終端環境設計，所有輸出都針對等寬字型最佳化
- **模組化架構**：字型、渲染器、轉換器、工具模組各自獨立，易於擴充和維護
- **漸進式功能**：核心功能開箱即用，進階功能按需使用

### 架構概覽

```
artforge/
├── cli.py              # 命令列入口
├── converters/         # 轉換器（文字、圖片）
│   ├── text_converter.py
│   └── image_converter.py
├── fonts/              # 字型引擎
│   ├── base_font.py    # 字型基類
│   ├── registry.py     # 字型註冊中心
│   └── *.py            # 9 款內建字型
├── renderers/          # 渲染器
│   ├── color.py        # ANSI 顏色渲染
│   ├── html.py         # HTML 匯出
│   └── svg.py          # SVG 匯出
└── utils/              # 工具模組
    ├── gallery.py      # 圖庫系統
    ├── file_utils.py   # 檔案操作
    └── terminal.py     # 終端工具
```

### 迭代規劃

- [x] v1.0 — 基礎文字轉 ASCII、9 款字型、ANSI 顏色、CLI 工具
- [x] v1.0 — 圖片轉 ASCII（BMP/PPM 原生支援）
- [x] v1.0 — HTML/SVG 匯出
- [x] v1.0 — 裝飾邊框系統
- [x] v1.0 — 圖庫管理系統
- [ ] v1.1 — 更多字型（計畫新增：Thin、Thick、Digital、Graffiti）
- [ ] v1.1 — 動畫效果（打字機效果、波浪動畫）
- [ ] v1.2 — Web 線上編輯器
- [ ] v1.2 — 更多圖片格式原生支援（PNG、JPEG）
- [ ] v2.0 — 外掛系統，支援社群字型和渲染器擴充

## 📦 打包與部署指南

### 使用 pip 安裝

```bash
# 從 GitHub 直接安裝
pip install git+https://github.com/gitstq/ArtForge.git

# 升級到最新版本
pip install --upgrade git+https://github.com/gitstq/ArtForge.git
```

### 使用 pipx 安裝（推薦）

pipx 可以建立隔離的虛擬環境，避免與其他套件衝突：

```bash
# 安裝 pipx（如果尚未安裝）
pip install pipx

# 使用 pipx 安裝 ArtForge
pipx install git+https://github.com/gitstq/ArtForge.git

# 升級
pipx upgrade ArtForge
```

### 從原始碼建構

```bash
git clone https://github.com/gitstq/ArtForge.git
cd ArtForge

# 安裝為可編輯模式（開發推薦）
pip install -e .

# 或建構分發套件
pip install build
python -m build
# 生成的檔案在 dist/ 目錄下
```

> **注意**：ArtForge 無需任何 C 編譯器或建構工具，純 Python 即可完成安裝。

## 🤝 貢獻指南

我們歡迎並感謝所有形式的貢獻！無論是提交 Bug、改進文件還是新增功能。

### 貢獻流程

1. **Fork** 本儲存庫
2. 建立特性分支：`git checkout -b feature/your-feature-name`
3. 提交變更（請遵循 [Conventional Commits](https://www.conventionalcommits.org/) 規範）：
   - `feat: 新增 XXX 功能`
   - `fix: 修復 XXX 問題`
   - `docs: 更新 XXX 文件`
   - `refactor: 重構 XXX 模組`
   - `test: 新增 XXX 測試`
4. 推送分支：`git push origin feature/your-feature-name`
5. 提交 **Pull Request**

### 開發環境建置

```bash
git clone https://github.com/gitstq/ArtForge.git
cd ArtForge
pip install -e .

# 執行測試
python -m pytest tests/ -v
```

### 程式碼規範

- 遵循 PEP 8 編碼規範
- 所有新功能需附帶對應的單元測試
- 提交訊息使用 Conventional Commits 格式

## 📄 開源協議說明

本專案基於 **MIT License** 開源。

```
MIT License

Copyright (c) 2025 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

這意味著你可以自由地使用、複製、修改、合併、發布、分發、再授權和/或銷售本軟體，唯一的要求是保留版權宣告和許可宣告。

---

# English

## 🎉 Project Introduction

**ArtForge** is a lightweight terminal ASCII art intelligent generation engine built with pure Python 3.8+ and zero external dependencies.

Inspired by trending creative tools on GitHub (like jaaz), we built a terminal-native version that is fast, beautiful, and requires no installation. All code is self-developed from scratch — 100% original implementation.

```
    _                  _       ____  _        _   ____            _
   / \   _ __  _ __   | |     / ___|| |_ __ _| | / ___| _   _ ___| |_ ___ _ __
  / _ \ | '_ \| '_ \  | |     \___ \| __/ _` | | \___ \| | | / __| __/ _ \ '__|
 / ___ \| |_) | |_) | | |____ ___) | || (_| | |  ___) | |_| \__ \ ||  __/ |
/_/   \_\ .__/| .__/  |_____|____/ \__\__,_|_| |____/ \__, |___/\__\___|_|
        |_|   |_|                                     |___/
```

## ✨ Core Features

- 🖋️ **9 Built-in Fonts** — Standard, Banner, Slant, Block, Shadow, Speed, Star, Mini, and Bubble — each with a distinct visual style
- 🌈 **Rich Color Rendering** — ANSI 256-color, True Color support, rainbow gradients, named colors, and hex color values
- 🖼️ **Image to ASCII Conversion** — Native BMP/PPM support out of the box, with optional Pillow for additional formats
- 📤 **Multi-format Export** — Terminal output, HTML web pages, SVG vector graphics, and plain text — export with one command
- 🎨 **Decorative Borders** — 5 border styles: round, square, double, star, and dash
- 📁 **Gallery System** — Save, load, search, and tag your ASCII art creations for easy management
- 🚀 **Zero Dependencies** — Built entirely on the Python standard library, no third-party packages required
- ⚡ **Full-featured CLI** — A comprehensive command-line interface for text conversion, image conversion, font preview, gallery management, and more
- 🧪 **Well-tested** — 74 unit tests with a 100% pass rate, ensuring code quality and reliability

## 🚀 Quick Start

### Requirements

- Python 3.8 or later
- No third-party dependencies needed

### Installation

```bash
# Option 1: Install from source
git clone https://github.com/gitstq/ArtForge.git
cd ArtForge
pip install -e .

# Option 2: Run directly without installation
cd ArtForge
PYTHONPATH=src python -m artforge text "Hello" --font banner
```

### Verify Installation

```bash
artforge --version
# ArtForge v1.0.0

artforge text "Hi" --font mini
#  /\  \  /
# |==|  \/
# |==|   |
```

## 📖 Detailed Usage Guide

### Text to ASCII Art

Use the `text` command to convert any text into ASCII art:

```bash
# Using the Banner font
artforge text "ArtForge" --font banner

# Using the Slant font
artforge text "Hello" --font slant

# Using the Mini font (compact style)
artforge text "Hi" --font mini
```

Mini font output example:

```
 /\  \  /
|==|  \/
|==|   |
```

### List Available Fonts

```bash
artforge list
```

Output:

```
  Available Fonts (9):

  Name         Display Name        Size       Chars
  ------------ ------------------ ---------- ----------
  standard     Standard            6x6        36
  banner       Banner              7x8        36
  slant        Slant               6x7        36
  block        Block               7x7        36
  shadow       Shadow              6x8        36
  speed        Speed               5x6        36
  star         Star                7x7        36
  mini         Mini                3x5        36
  bubble       Bubble              5x6        36
```

### Rainbow Mode

Add a vibrant rainbow gradient to your ASCII art:

```bash
artforge text "Hello" --rainbow
```

### Custom Colors

Both named colors and hex values are supported:

```bash
# Using a named color
artforge text "ArtForge" --color red

# Using a hex color value
artforge text "ArtForge" --color "#ff6600"
```

### Border Decoration

Add decorative borders around your ASCII art:

```bash
# Round border
artforge text "Hi" --font mini --border round

# Double-line border
artforge text "Hello" --font standard --border double

# Available border styles: round, square, double, star, dash
```

Round border example:

```
  ╭──────────╮
  │ /\  \  / │
  │|==|  \/  │
  │|==|   |  │
  ╰──────────╯
```

### Export to HTML

```bash
# Generate ASCII art and save to a file
artforge text "Hello" -o art.txt

# Export to HTML (dark background, green text)
artforge export art.txt --format html

# Custom colors
artforge export art.txt --format html --color "#00ff00" --bg-color "#1a1a2e"
```

### Export to SVG

```bash
artforge text "Hello" -o art.txt
artforge export art.txt --format svg --color "#00ff00" --bg-color "#0d1117"
```

### Preview All Fonts

Preview all fonts at once with a single command:

```bash
# Preview all fonts
artforge preview --text "Hi"

# Preview a specific font
artforge preview --text "Hello" --font banner
```

### Image to ASCII

Convert image files into ASCII art:

```bash
# Basic usage (default width: 80 characters)
artforge image photo.bmp --width 80

# Specify height
artforge image photo.bmp --width 100 --height 40

# Use a different character set
artforge image photo.bmp --charset detailed

# Available character sets: standard, detailed, blocks, binary, minimal
```

> **Tip**: BMP and PPM formats are supported natively. Install Pillow for additional format support (JPG, PNG, etc.).

### Gallery Management

Save and manage your ASCII art creations:

```bash
# Save artwork to the gallery
echo "art" | artforge gallery save myart --tags cool

# Save from a file
artforge gallery save myart --input art.txt --tags cool awesome

# List all saved items
artforge gallery list

# Load artwork
artforge gallery load myart

# Search by tag
artforge gallery search cool

# Delete artwork
artforge gallery delete myart
```

## 💡 Design Philosophy & Roadmap

### Design Philosophy

ArtForge is guided by one core principle: **"Lightweight is Right"**.

- **Zero Dependencies** — Built exclusively with the Python standard library. No third-party packages, ensuring it runs on any Python 3.8+ environment out of the box
- **Terminal-Native** — Designed specifically for terminal environments, with all output optimized for monospace fonts
- **Modular Architecture** — Fonts, renderers, converters, and utility modules are fully decoupled, making the codebase easy to extend and maintain
- **Progressive Features** — Core functionality works out of the box; advanced features are available when needed

### Architecture Overview

```
artforge/
├── cli.py              # Command-line entry point
├── converters/         # Converters (text, image)
│   ├── text_converter.py
│   └── image_converter.py
├── fonts/              # Font engine
│   ├── base_font.py    # Font base class
│   ├── registry.py     # Font registry
│   └── *.py            # 9 built-in fonts
├── renderers/          # Renderers
│   ├── color.py        # ANSI color rendering
│   ├── html.py         # HTML export
│   └── svg.py          # SVG export
└── utils/              # Utilities
    ├── gallery.py      # Gallery system
    ├── file_utils.py   # File operations
    └── terminal.py     # Terminal utilities
```

### Roadmap

- [x] v1.0 — Basic text-to-ASCII conversion, 9 fonts, ANSI colors, CLI tool
- [x] v1.0 — Image-to-ASCII conversion (native BMP/PPM support)
- [x] v1.0 — HTML/SVG export
- [x] v1.0 — Decorative border system
- [x] v1.0 — Gallery management system
- [ ] v1.1 — Additional fonts (planned: Thin, Thick, Digital, Graffiti)
- [ ] v1.1 — Animation effects (typewriter, wave animation)
- [ ] v1.2 — Web-based online editor
- [ ] v1.2 — Native support for more image formats (PNG, JPEG)
- [ ] v2.0 — Plugin system for community fonts and renderer extensions

## 📦 Packaging & Deployment

### Install via pip

```bash
# Install directly from GitHub
pip install git+https://github.com/gitstq/ArtForge.git

# Upgrade to the latest version
pip install --upgrade git+https://github.com/gitstq/ArtForge.git
```

### Install via pipx (Recommended)

pipx creates an isolated virtual environment to avoid conflicts with other packages:

```bash
# Install pipx (if not already installed)
pip install pipx

# Install ArtForge with pipx
pipx install git+https://github.com/gitstq/ArtForge.git

# Upgrade
pipx upgrade ArtForge
```

### Build from Source

```bash
git clone https://github.com/gitstq/ArtForge.git
cd ArtForge

# Install in editable mode (recommended for development)
pip install -e .

# Or build distribution packages
pip install build
python -m build
# Generated files are in the dist/ directory
```

> **Note**: ArtForge requires no C compilers or build tools. Pure Python is all you need.

## 🤝 Contributing

We welcome and appreciate contributions of all kinds — whether it's reporting bugs, improving documentation, or adding new features.

### Contribution Workflow

1. **Fork** this repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes (please follow the [Conventional Commits](https://www.conventionalcommits.org/) specification):
   - `feat: add XXX feature`
   - `fix: resolve XXX issue`
   - `docs: update XXX documentation`
   - `refactor: refactor XXX module`
   - `test: add XXX tests`
4. Push the branch: `git push origin feature/your-feature-name`
5. Submit a **Pull Request**

### Development Setup

```bash
git clone https://github.com/gitstq/ArtForge.git
cd ArtForge
pip install -e .

# Run tests
python -m pytest tests/ -v
```

### Code Standards

- Follow PEP 8 coding conventions
- All new features must include corresponding unit tests
- Commit messages should use the Conventional Commits format

## 📄 License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2025 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

You are free to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, provided that the copyright notice and permission notice are preserved.
