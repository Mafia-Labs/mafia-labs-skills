# Mafia Labs Skills

Welcome to the **Mafia Labs Skills** repository. This project serves as a centralized hub for custom skills, workflows, and tools designed to enhance the capabilities of AI assistants, optimize open-source resources, and improve AI tooling across the board. 


Our goal is to build tools that align with the **Mafia Labs philosophy**: creating high-leverage, practical solutions that transform generic models into specialized, highly effective systems. Whether it's for OpenCode, Claude, Cursor, or other AI-driven environments, these skills are built to execute complex tasks safely and systematically.

## 🚀 Available Skills

### [Frontier Plan OpenCode Executor](./frontier-plan-opencode-executor)
Execute frontier-AI implementation plans safely inside OpenCode using non-frontier coding models (DeepSeek v4 Pro, GPT-4o, Gemini Flash, etc.). This skill forces the agent to reality-check the repository, execute incrementally, verify after every step, and inspect diffs, preventing the classic "thrashing" and scope creep of small models attempting large PRs.

### [Repo First Defense](./repo-first-defense)
Defensive audit skill for AI-native repositories. Use it to check for supply chain risks, npm/pnpm malicious packages, leaked secrets, prompt injection in instructions, prompts, skills, and MCP configs, unsafe GitHub Actions setups, and general repository security hardening before production or deployment.

### [Media Downloader](./media-downloader)
Download and verify photos, videos, and carousels from Instagram, X, LinkedIn,
YouTube, and other sites with Codex. Keep the original order, media, and
available post metadata. Save timestamped transcripts from platform captions or
transcribe the audio locally with Whisper.

---

## 📦 How to Install

Integration depends on the target environment (OpenCode, Claude, Cursor, etc.). For most skills, you can integrate them as follows:

1. Clone this repository or download the specific skill folder you need.
2. Follow the specific instructions inside the skill's `SKILL.md` or `README.md`.
3. For OpenCode specifically, move the chosen skill folder into your OpenCode skills directory (typically `~/.config/opencode/skills/`).

**Example OpenCode Installation:**
```bash
cp -r frontier-plan-opencode-executor ~/.config/opencode/skills/
```

## 🤝 Contributing
We welcome improvements to our skills! Feel free to submit Pull Requests to improve verification heuristics, add new use cases, expand our collection of specialized workflows, or share new skills that align with the Mafia Labs philosophy.

## 📄 License
All skills in this repository are open source and provided under the MIT License unless stated otherwise.
