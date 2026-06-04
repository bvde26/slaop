# 🛑 SLAOP: Universal Session Handoff Framework

**Properly end your work session. Capture progress, save context, clear your mind, and resume fresh tomorrow — automatically.**

Better than `/compact` + `/clear` combined.

---

## The Problem

Every developer faces this:

```
End of day:
  ❌ I've made progress but context is messy
  ❌ I need a fresh start tomorrow
  ❌ But I'll lose important context
  ❌ No proper way to handoff to myself

Options:
  /compact: Compresses messages (lose nuance)
  /clear: Resets completely (lose everything)
  Save notes: Manual + inconsistent
  Git commits: Captures code, not decisions
```

---

## The Solution: /slaop

**One command that:**

1. **📋 Captures your session** (10 structured questions + auto-detection from transcript)
2. **💾 Saves everything** (recap + decisions + project wisdom)
3. **🔒 Safe commits** (file-aware, reviews before committing)
4. **🧹 Clears context** (atomic cleanup)
5. **📖 Auto-resumes fresh** (project context instantly loaded)
6. **🤖 Auto-triggers** (at 50%, 70%, 85% context usage)

---

## How It Works

### Simple Workflow

```
You: /slaop
System:
  1. ❓ Ask 10 deep questions (auto-detect hints from transcript)
  2. 💾 Save recap to memory files
  3. 📝 Add project wisdom (gotchas, patterns, decisions)
  4. 🔒 Show files to commit (with safety checks)
  5. ✅ Commit reviewed work
  6. 🧹 /clear (wipe context)
  7. 📖 Auto-load project context
  8. ✨ Resume fresh, fully informed

Result: Clean slate + full context. Ready for next session.
```

### Context Auto-Trigger

```
Context Monitor (runs quietly):
  0-40%:   ✅ Normal work
  40-50%:  🔔 "Getting full, wrap up?" suggestion
  50-70%:  ⚠️  "Really should do this" warning
  70-85%:  🚨 "Last chance" message
  85%+:    🤖 Auto-execute /slaop (5-second cancel window)
```

### Project Wisdom (Compound Learning)

Every session adds to your **project knowledge base**:

```markdown
project-wisdom.md

## ✅ What Works Well
- Patterns proven in this project
- Approaches that succeeded

## ⚠️ Gotchas & Workarounds
- Known edge cases
- How to handle them

## 🏗️ Architecture Decisions
- Why certain choices were made
- Context for future sessions

## ⚡ Performance Lessons
- Optimization findings
- Performance gotchas

## 🧠 Common Mistakes to Avoid
- Things that didn't work
- Why to avoid them
```

Each session compounds knowledge. Hotter project = smarter decisions.

---

## Installation

### Via pip (Recommended)

```bash
pip install slaop
```

### From source

```bash
git clone https://github.com/bramvdelst/slaop.git
cd slaop
pip install -e .
```

---

## Quick Start

### 1. Initialize project

```bash
slaop init ~/my-project
```

Creates:
- `project-wisdom.md` (knowledge base)
- `.slaop-config.yaml` (settings)

### 2. End your session

```bash
slaop
```

Or use auto-trigger at 50%+ context.

### 3. Next session

Everything reloads automatically:

```
📝 Project Wisdom Loaded:
  - Remember: route params must be URI decoded
  - What Works: Firebase + PWA combo
  - Architecture: Why PWA? → Spotty WiFi
```

---

## The 10 Questions (Deep Interview)

**Work Done (Q1-3):**
1. What features/code did you add?
2. What bugs did you fix?
3. What refactoring did you do?

**Blockers (Q4-5):**
4. What external blockers exist?
5. What decisions are unclear?

**Quality (Q6-7):**
6. Did you add/update tests?
7. Any tech debt introduced?

**Next Session (Q8-10):**
8. Top 3 priorities for next session?
9. Which files need attention?
10. Context for next session?

**Bonus (Q11-13, wisdom capture):**
11. What gotchas did you hit?
12. What pattern worked well?
13. Any architecture insights?

---

## Safety Features

### File-Aware Commit

```
Before committing, you see:

✏️  Modified (safe):
    M src/components/Map.tsx
    M docs/architecture.md

➕ Added (safe):
    A src/hooks/useWisdom.ts

🚨 DANGEROUS (excluded):
    ❌ .env ← secrets
    ❌ *.log ← logs
    ❌ node_modules/ ← too large

You confirm before committing.
```

### Auto-Excluded Files

```yaml
unsafe_patterns:
  - .env*          # Secrets
  - *.log          # Logs
  - node_modules/  # Dependencies
  - .DS_Store      # System files
  - debug.js       # Debug code
  - __pycache__/   # Cache
```

---

## Comparison

| Feature | `/compact` | `/slaop` | `/clear` |
|---------|-----------|---------|---------|
| **Compresses messages** | ✅ | ❌ | ❌ |
| **Stay in session** | ✅ | 🔄 (new) | ❌ |
| **Saves recap** | ❌ | ✅ | ❌ |
| **Safe commits** | ❌ | ✅ | ❌ |
| **Project wisdom** | ❌ | ✅ | ❌ |
| **Auto-triggers** | ❌ | ✅ | ❌ |
| **Context available after** | 30% | 100% | 0% |

---

## Adapters

Works with:

- ✅ **Claude Code** (native skill)
- 🔄 **VS Code** (extension, coming soon)
- 🔄 **GitHub Actions** (CI/CD, coming soon)
- 🔄 **CLI** (standalone tool, coming soon)

---

## Example Session

```
You work for 2 hours on Texel Rating project...

[Context reaches 50%]

System: 🔔 Context 50% full. Use /slaop to wrap up?
You: /slaop

[Interview]
Q1: "What features?" → "Added FAQ section, dark mode toggle"
Q2: "What bugs?" → "Fixed route param parsing"
Q3: "What refactoring?" → "Cleaned up localStorage"
...
Q11: "Gotchas?" → "URI decoding needs to happen for special chars"

[Files to commit]
✏️  src/components/FAQ.tsx
✏️  src/components/DarkMode.tsx
✏️  src/utils/parsing.js

[Wisdom saved]
project-wisdom.md updated:
  + "Route params: must URI decode"
  + "Dark mode toggle: works well with inline styles"

[Clear + Resume]
✓ Context cleared
✓ Project reloaded:
    Git: "main ← latest 3 commits"
    MISSION.md: "Current status, priorities"
    Wisdom: "Gotchas, patterns, decisions"

[Next day]
You: ...continue where you left off
```

---

## Real-World Benefits

- **30 min saved/day** — No restart friction, no losing context
- **Better decisions** — Project wisdom compounds
- **Safer commits** — Files reviewed before committing
- **Team clarity** — Structured session recaps vs random notes
- **Learning** — You see what worked, what didn't

---

## Configuration

Create `~/.slaop/config.yaml`:

```yaml
# Context trigger levels (%)
suggest_threshold: 50
warn_threshold: 70
auto_threshold: 85

# Auto-confirm timeout (seconds)
auto_confirm_time: 5

# Files to exclude from commits
unsafe_patterns:
  - .env*
  - *.log
  - node_modules/

# Tools to integrate with
tools:
  git: true
  firebase: true
  github: true

# Adapters
adapters:
  claude_code: true
  vscode: false
  cli: true
```

---

## Why This Matters

You spend 8 hours working. Every 4-5 hours, context gets full.

**Current workflow:**
- `/compact` → lose nuance, stay stuck in session
- `/clear` → lose everything, restart from scratch
- Notes → inconsistent, incomplete

**SLAOP workflow:**
- Structured capture (10 Qs, not random notes)
- Safe handoff (commits reviewed)
- Knowledge compounds (project wisdom grows)
- Context preserved (full reload, no loss)

**Net effect:** You're 30% more productive, make better decisions, never lose important context.

---

## Contributing

We're building this together. Issues, PRs, suggestions welcome:

- [GitHub Issues](https://github.com/bramvdelst/slaop/issues)
- [Discussions](https://github.com/bramvdelst/slaop/discussions)

---

## License

MIT. Use it, fork it, share it.

---

## Inspired By

- Claude Code `/clear` + `/compact`
- Git commit discipline
- Personal knowledge management
- Session-based workflows

---

**Made with ❤️ by [Bram van den Elst](https://bramvdelst.com)**

⭐ If this saves you time, consider starring on GitHub!
