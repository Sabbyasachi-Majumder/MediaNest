## 📸 MediaNest

A safe, intelligent personal media manager for detecting, organizing, and cleaning duplicate photos & videos.

MediaNest is a backend-first, safety-focused toolkit designed to help individuals regain control of messy photo and video libraries.

---

## 📚 Table of Contents

- [📸 MediaNest](#-medianest)
- [📚 Table of Contents](#-table-of-contents)
- [🎯 Why this tool exists](#-why-this-tool-exists)
- [🧠 How it solves the problems](#-how-it-solves-the-problems)
  - [1️⃣ `segregator.py`](#1️⃣-segregatorpy)
  - [2️⃣ `verifier.py`](#2️⃣-verifierpy)
- [✨ Features](#-features)
- [📁 Project Structure](#-project-structure)
- [🧩 Requirements](#-requirements)
- [🚀 Installation](#-installation)
  - [1️⃣ Clone the repository](#1️⃣-clone-the-repository)
  - [2️⃣ (Recommended) Create a virtual environment](#2️⃣-recommended-create-a-virtual-environment)
    - [Windows](#windows)
    - [Linux / macOS](#linux--macos)
- [🛠 How to Use](#-how-to-use)
  - [1️⃣ Segregator – Move duplicate files](#1️⃣-segregator--move-duplicate-files)
    - [Workflow](#workflow)
  - [2️⃣ Verifier – Safety check \& cleanup](#2️⃣-verifier--safety-check--cleanup)
    - [Workflow](#workflow-1)
- [📌 Input Expectations](#-input-expectations)
- [🧰 Technology Stack](#-technology-stack)
- [🗺 Planned Features \& Product Roadmap](#-planned-features--product-roadmap)
  - [📱 Device-Aware Organization](#-device-aware-organization)
  - [📅 Chronological Structuring](#-chronological-structuring)
  - [🧠 Intelligent Duplicate Detection](#-intelligent-duplicate-detection)
  - [🏷 Structured Renaming Engine](#-structured-renaming-engine)
  - [⚙ Configuration \& Automation](#-configuration--automation)
  - [🔁 Safety \& Recovery Enhancements](#-safety--recovery-enhancements)
  - [🗄 Scalability \& Performance Layer](#-scalability--performance-layer)
  - [☁ Cloud Export Awareness](#-cloud-export-awareness)
- [🧱 Backend-First Architecture](#-backend-first-architecture)
- [🚀 Product Direction](#-product-direction)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)
- [💡 Final Note](#-final-note)

---

## 🎯 Why this tool exists

People who capture a lot of photos and videos (smartphones, cameras, drones, WhatsApp forwards, cloud syncs, etc.) almost always end up with:

- Multiple near-identical copies of the same media file
- Automatically generated duplicate names like:
  - `IMG_20250115_123456(1).jpg`
  - `photo copy.jpg`
  - `WhatsApp Image 2025-02-10 at 14.35.22(2).jpeg`
  - `PXL_20241225_194300 copy 2.mp4`

- Very time-consuming and risky manual cleanup in file explorers
- High chance of **accidentally deleting original files**
- Nested duplicate folders (`duplicates/duplicates/...`) after multiple script runs
- No reliable way to verify whether files are truly safe to delete

This project provides a **structured, educational, safe, and extensible** solution written in modern Python — ideal for learning enterprise-style application development while solving a real-world problem.

---

## 🧠 How it solves the problems

The application consists of **two clearly separated tools**, each with a single responsibility:

---

### 1️⃣ `segregator.py`

- Detects near-duplicates using filename patterns + size similarity
- Moves only extra copies into a dedicated `duplicates/` subfolder
- **Never scans or re-processes** files already inside `duplicates/`
- Preserves original folder structure inside `duplicates/`
- Shows full preview before any move

---

### 2️⃣ `verifier.py`

- Analyzes every file inside `duplicates/`
- Finds matching originals in the parent folder tree
- Supports:
  - **Fast mode** → name + size
  - **Strong mode** → name + size + SHA256 content hash

- Classifies matches as:
  - `strong`
  - `medium`
  - `weak`
  - `no-match`

- Only after verification offers option to **permanently delete** `duplicates/`
- Requires explicit confirmation phrase:

```
DELETE DUPLICATES
```

This strict separation of **move** vs **verify & destroy** operations drastically reduces risk.

---

## ✨ Features

- Filename normalization (`(N)`, `copy`, `copy of`, `edited`, etc.)
- Size similarity filtering
- Optional full SHA256 content verification
- Automatic exclusion of `duplicates/` folder (no nesting)
- Action preview before move/delete
- Match strength classification
- Explicit deletion confirmation phrase
- Modular architecture
- Zero external dependencies (standard library only)

---

## 📁 Project Structure

```
photo-mover/
├── src/                        # Shared logic & modules
│   ├── __init__.py
│   ├── config.py
│   ├── normalize.py
│   ├── utils.py
│   ├── grouping.py             # Used by segregator
│   ├── keeper.py               # Used by segregator
│   ├── mover.py                # Used by segregator
│   ├── duplicate_matcher.py    # Used by verifier
│   ├── duplicate_verifier.py   # Used by verifier
│   └── duplicate_cleanup.py    # Used by verifier
│
├── segregator.py               # Duplicate mover tool
├── verifier.py                 # Verification & cleanup tool
├── README.md
├── .gitignore
├── LICENSE                     # MIT or your chosen license
└── .vscode/
    └── settings.json           # Optional
```

---

## 🧩 Requirements

- **Python 3.8 or higher**

---

## 🚀 Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/photo-mover.git
cd photo-mover
```

### 2️⃣ (Recommended) Create a virtual environment

```bash
python -m venv venv
```

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

No additional packages are required.

---

## 🛠 How to Use

---

### 1️⃣ Segregator – Move duplicate files

```bash
python segregator.py
```

#### Workflow

1. Enter the folder path to clean
2. Tool scans and groups similar files
3. Preview is shown
4. Confirm → extra copies are moved to `duplicates/`

---

### 2️⃣ Verifier – Safety check & cleanup

```bash
python verifier.py
```

#### Workflow

1. Enter parent folder containing `duplicates/`
2. Choose mode:
   - `1` → Fast (name + size)
   - `2` → Strong (name + size + SHA256 hash)

3. Review classification summary
4. If confident → press `d`
5. Type:

```
DELETE DUPLICATES
```

to permanently remove the folder.

---

## 📌 Input Expectations

| Tool            | Prompt Text                                             | What You Should Enter                                | Example            |
| --------------- | ------------------------------------------------------- | ---------------------------------------------------- | ------------------ |
| `segregator.py` | `Folder path to scan:`                                  | Folder that may contain duplicates                   | `D:\Photos\Camera` |
| `verifier.py`   | `Enter parent folder path (must contain 'duplicates'):` | Parent folder containing the `duplicates/` subfolder | `D:\Photos\2025`   |

⚠️ **Important:**
`verifier.py` expects the **parent folder**, not the `duplicates/` folder itself.

---

## 🧰 Technology Stack

| Category         | Modules / Features Used   | Purpose                      |
| ---------------- | ------------------------- | ---------------------------- |
| Language         | Python 3.8+               | Core runtime                 |
| Filesystem       | `pathlib.Path`            | Cross-platform path handling |
| Pattern Matching | `re`                      | Filename normalization       |
| Hashing          | `hashlib.sha256`          | Strong content verification  |
| File Operations  | `shutil.rmtree()`         | Recursive folder deletion    |
| Data Structures  | `collections.defaultdict` | Efficient grouping           |
| Type Hints       | `typing`                  | Code clarity                 |
| Error Handling   | `try/except`, `traceback` | Safe execution               |

✅ Zero external dependencies.

---

Perfect — here is a **tightened, product-oriented, professional Roadmap section**.

It removes verbosity, avoids version breakdowns, and reads like a growing product — not just a side project.

You can directly replace your current roadmap with this.

---

## 🗺 Planned Features & Product Roadmap

Photo Mover is designed to evolve from a safe duplicate-cleaning utility into a structured, intelligent media organization platform. The roadmap focuses on increasing automation, intelligence, scalability, and user experience — while maintaining a backend-first architecture.

---

### 📱 Device-Aware Organization

Leverage EXIF metadata to automatically group media by capture device (e.g., iPhone, Canon, DJI, GoPro).

This enables structured outputs such as:

- `By_Device/iPhone/`
- `By_Device/Canon/`
- `By_Device/DJI/`
- `By_Device/Unknown/`

Ideal for multi-device environments and large personal archives.

---

### 📅 Chronological Structuring

Automatically organize media using capture timestamps instead of filesystem dates.

Supported output formats may include:

- `2025/01/29/`
- `2025/January/`
- `2025/Q1/`
- Event-based folder naming

This enables clean archival storage and long-term maintainability.

---

### 🧠 Intelligent Duplicate Detection

Enhance duplicate detection beyond filename + size using:

- SHA256 content hashing
- Perceptual hashing for visually similar images
- Cropped / rotated / resized similarity matching

This improves accuracy for real-world photo libraries where edits and exports are common.

---

### 🏷 Structured Renaming Engine

Introduce customizable renaming templates such as:

```
Trip_{date}_{index}.jpg
Device_{model}_{timestamp}.mp4
```

This standardizes messy filenames and improves discoverability.

---

### ⚙ Configuration & Automation

Introduce external configuration support (`config.toml` / `config.yaml`) to allow users to define:

- Size tolerances
- Duplicate patterns
- Excluded folders
- Default verification modes
- Output structure rules

Expand CLI capabilities using structured arguments to enable:

- Scriptable execution
- Automation workflows
- Integration with backup pipelines

---

### 🔁 Safety & Recovery Enhancements

Add session logging and undo capability to restore moved files if needed.

This strengthens the safety-first philosophy of the system.

---

### 🗄 Scalability & Performance Layer

Introduce optional indexing (e.g., SQLite) to:

- Cache computed hashes
- Accelerate repeat scans
- Enable incremental processing
- Improve performance for large (50k+ file) libraries

Add progress indicators for better transparency during long operations.

---

### ☁ Cloud Export Awareness

Add smart handling for exported datasets from platforms such as Google Photos, iCloud, and messaging apps to reduce false positives and improve grouping logic.

---

## 🧱 Backend-First Architecture

Photo Mover is currently built as a **backend-only, CLI-driven system**.

The focus is on:

- Reliable detection logic
- Modular architecture
- Safety-first file operations
- Clean separation of concerns

Once the core intelligence and feature set mature, a user interface layer may be introduced.

Possible directions include:

- Desktop application
- Web-based dashboard
- Hybrid CLI with visual preview

Any UI layer will strictly consume backend services, preserving automation, scriptability, and architectural integrity.

---

## 🚀 Product Direction

The long-term goal is to position Photo Mover as:

> A safe, automation-ready, extensible media organization engine built with clean backend architecture principles.

The emphasis remains on reliability, intelligent processing, and scalable design — with user experience layered on top after the core system reaches maturity.

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a branch:

   ```bash
   git checkout -b feature/device-grouping
   ```

3. Commit changes:

   ```bash
   git commit -m "Add device-based grouping using EXIF"
   ```

4. Push:

   ```bash
   git push origin feature/device-grouping
   ```

5. Open a Pull Request

---

## 📄 License

MIT License
See the `LICENSE` file for full details.

---

## 💡 Final Note

Built for people who want:

- Clean photo libraries
- Safer duplicate handling
- Enterprise-style Python architecture
- Real-world project practice

---

**Happy cleaning & learning!** 🚀
