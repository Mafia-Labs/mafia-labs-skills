# Mafia Labs - OpenCode Skills

Welcome to the **Mafia Labs OpenCode Skills** repository. This project serves as a centralized hub for custom skills designed to enhance the capabilities, discipline, and execution safety of AI coding agents running in OpenCode and similar environments.

Our goal is to build tools that transform generic coding models into disciplined senior engineers, capable of executing complex tasks safely and systematically.

## 🚀 Available Skills

### [Frontier Plan OpenCode Executor](./frontier-plan-opencode-executor)
Execute frontier-AI implementation plans safely inside OpenCode using non-frontier coding models (DeepSeek v4 Pro, GPT-4o, Gemini Flash, etc.). This skill forces the agent to reality-check the repository, execute incrementally, verify after every step, and inspect diffs, preventing the classic "thrashing" and scope creep of small models attempting large PRs.

---

## 📦 How to Install

You can easily integrate these skills into your local OpenCode environment:

1. Clone this repository or download the specific skill folder you need.
2. Move the chosen skill folder into your OpenCode skills directory (typically `~/.config/opencode/skills/`).
3. Ensure the folder contains the required `SKILL.md` file.

**Example Installation:**
```bash
cp -r frontier-plan-opencode-executor ~/.config/opencode/skills/
```

## 🤝 Contributing
We welcome improvements to our skills! Feel free to submit Pull Requests to improve verification heuristics, add new use cases, or expand our collection of specialized agent workflows.

## 📄 License
All skills in this repository are open source and provided under the MIT License unless stated otherwise.
