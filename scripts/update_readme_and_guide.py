"""
update_readme_and_guide.py
Updates README.md catalog to all 95 current problems + documents the auto-detector,
updates TRAVEL_GUIDE.md for Week 2 (Days 1-7),
and recreates LeetCode-Solutions-Java.zip.
"""

import os
import re
import zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def parse_metadata(filepath):
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # Extract Problem ID & Title
    prob_m = re.search(r"Problem:\s*(\d+)\.\s*([^\n\r]+)", content)
    if prob_m:
        pid = int(prob_m.group(1))
        title = prob_m.group(2).strip()
    else:
        fn = os.path.basename(filepath)
        m = re.search(r"LC(\d+)_([A-Za-z0-9]+)\.java", fn)
        pid = int(m.group(1)) if m else 0
        title = m.group(2) if m else fn

    # Extract Difficulty
    diff_m = re.search(r"Difficulty:\s*([^\n\r]+)", content)
    diff = diff_m.group(1).strip() if diff_m else "Medium"
    if "Easy" in diff:
        diff_badge = "🟢 Easy"
    elif "Hard" in diff:
        diff_badge = "🔴 Hard"
    else:
        diff_badge = "🟡 Medium"

    # Extract Category
    cat_m = re.search(r"Category:\s*([^\n\r]+)", content)
    cat = cat_m.group(1).strip() if cat_m else "Algorithms"

    # Extract Time & Space
    time_m = re.search(r"Time Complexity:\s*([^\n\r]+)", content)
    time_c = time_m.group(1).strip() if time_m else "O(N)"
    time_c = time_c.replace("O(", "$O(").replace(")", ")$") if not time_c.startswith("$") else time_c

    space_m = re.search(r"Space Complexity:\s*([^\n\r]+)", content)
    space_c = space_m.group(1).strip() if space_m else "O(1)"
    space_c = space_c.replace("O(", "$O(").replace(")", ")$") if not space_c.startswith("$") else space_c

    return {
        "id": pid,
        "title": title,
        "difficulty": diff_badge,
        "category": cat,
        "time": time_c,
        "space": space_c,
        "filename": os.path.basename(filepath)
    }

def update_readme():
    print("[*] Updating README.md...")
    java_files = [os.path.join(ROOT, f) for f in os.listdir(ROOT) if f.startswith("LC") and f.endswith(".java")]
    metadata_list = [parse_metadata(f) for f in java_files]
    metadata_list.sort(key=lambda x: x["id"])

    table_rows = []
    for i, item in enumerate(metadata_list, 1):
        idx_str = f"{i:02d}"
        table_rows.append(
            f"| {idx_str} | {item['id']} | {item['title']} | {item['difficulty']} | {item['category']} | {item['time']} | {item['space']} | [`{item['filename']}`](./{item['filename']}) |"
        )

    table_text = "\n".join(table_rows)

    readme_content = f"""# LeetCode Solutions in Java 🚀

A curated collection of **{len(metadata_list)} comprehensive, production-grade Java solutions** to top LeetCode algorithm and data structure problems. Each solution includes problem statement references, algorithmic breakdowns, Big-O time and space complexity analyses, and self-contained executable `main()` test cases.

---

## ⚡ Intelligent Auto-Detector & Mobile Submissions Runner

This repository includes an autonomous **Auto-Detector & Daily Submissions Engine** designed for seamless contribution streaks from Android (Termux) or any desktop environment.

### 📱 One-Command Daily Automation
```bash
./auto_submit.sh
# or: ./run_day.sh
```
- **Self-Detecting**: Scans repository history and automatically detects which problems have already been uploaded and which day is pending.
- **Sequential Commits**: Submits the 6 daily problems sequentially with formatted commit messages (`feat(leetcode): solve LCxxxx ...`).
- **Crash-Safe & Idempotent**: Resumes seamlessly if interrupted without duplicating commits.
- **Zero Configuration Needed**: Run once per day while on mobile/travel and it handles the rest!

To check current progress without submitting:
```bash
./run_day.sh status
```

---

## 📋 Problem Catalog ({len(metadata_list)} Solutions)

| # | Problem ID | Title | Difficulty | Category / Pattern | Time Complexity | Space Complexity | Solution File |
|---|---|---|---|---|---|---|---|
{table_text}

---

## 🛠 Compilation & Execution

Each Java file is completely standalone and includes its own `main` test runner.

```bash
# Compile any single solution
javac LC0001_TwoSum.java

# Run test cases
java LC0001_TwoSum
```

To compile all files at once:
```bash
javac *.java
```
"""

    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
        f.write(readme_content)
    print(f"[+] README.md updated with {len(metadata_list)} cataloged problems.")

def update_travel_guide():
    print("[*] Updating TRAVEL_GUIDE.md...")
    guide_content = """# LeetCode Multi-Week Auto-Submissions Guide (Weeks 4-14)

Maintain your daily 6-problem Java GitHub streak effortlessly either from the **Vercel One-Click Web Control Center** or from **Termux / Desktop CLI** via `./auto_submit.sh`.

---

## Option 1: Vercel One-Click Website (Any Device)

Open your deployed Vercel dashboard from desktop or phone:
1. The page **auto-updates live from GitHub** (`main` branch + `staging/manifest.json`) every time you open or refocus it.
2. Click **"Push Week X Day Y (6 Solutions)"** once to create all 6 sequential `feat(leetcode): solve ... in Java` commits directly on GitHub under `adminsharpcode`.
3. GitHub Actions (`sync-catalog.yml`) automatically refreshes `README.md`, `TRAVEL_GUIDE.md`, and `LeetCode-Solutions-Java.zip` in the background.

---

## Option 2: Termux / Desktop Zero-Friction CLI

Every day, simply run:

```bash
cd ~/leetcode-solutions-java
./auto_submit.sh
```

*(Alternatively: `./run_day.sh` or `python scripts/detector.py --run-next`)*

### Checking Multi-Week Status

```bash
./auto_submit.sh status
```

---

## Queued Multi-Week Syllabus (Weeks 4-14, 462 Problems Total)

- **Week 04**: Backtracking, Greedy, 2D DP, Shortest Paths & Heaps
- **Week 05**: Arrays, Matrix & Two Pointers
- **Week 06**: Strings, Parsing & Sliding Window
- **Week 07**: Linked Lists, Stacks & Monotonic Structures
- **Week 08**: Binary Trees, BST & N-ary Trees
- **Week 09**: Graphs, BFS, DFS & Union-Find
- **Week 10**: Binary Search, Sorting & Greedy
- **Week 11**: Dynamic Programming I (1D & Knapsack)
- **Week 12**: Dynamic Programming II (Grid, Game & Intervals)
- **Week 13**: Backtracking, Divide & Conquer & Bit Manipulation
- **Week 14**: Design, Data Structures & Geometry

---

## Manual Override (Optional)

```bash
./auto_submit.sh week05 1    # Run Week 5 Day 1 explicitly
./auto_submit.sh week04 2    # Run Week 4 Day 2 explicitly
```
"""
    with open(os.path.join(ROOT, "TRAVEL_GUIDE.md"), "w", encoding="utf-8") as f:
        f.write(guide_content)
    print("[+] TRAVEL_GUIDE.md updated.")

def package_zip():
    print("[*] Creating LeetCode-Solutions-Java.zip...")
    zip_path = os.path.join(ROOT, "LeetCode-Solutions-Java.zip")
    if os.path.exists(zip_path):
        os.remove(zip_path)

    # Files and folders to include
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(ROOT):
            dirs[:] = [d for d in dirs if d not in (".git", "__pycache__", "node_modules", ".playwright_session", ".vercel")]
            for file in files:
                if file.endswith(".zip") or file.endswith(".class"):
                    continue
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, ROOT)
                zf.write(full_path, rel_path)
    print(f"[+] Zip package created successfully: {zip_path}")

if __name__ == "__main__":
    update_readme()
    update_travel_guide()
    package_zip()
