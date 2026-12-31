# Kurtash (Kurtaš)

Kurtaš (or kurtash) is an ancient Near Eastern term from the Achaemenid (Ancient Persian) Empire that translates generally to "worker" or "dependent laborer".

- [Karpathy LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)

## Docs

[Browse the Kurtash documentation site](https://mosioc.github.io/kurtash/).

### Courses

- [Machine Learning (EN)](./docs/machine-learning/en/0.md)
- [Metaheuristic Algorithms (EN)](./docs/metaheuristic-algorithms/en/0.md)
- [Metaheuristic Algorithms (FA)](./docs/metaheuristic-algorithms/fa/0.md)
- [Grokking Deep Reinforcement Learning (EN)](./docs/deep-reinforcement-learning/en/0.md)
- [Grokking Deep Reinforcement Learning (FA)](./docs/deep-reinforcement-learning/fa/0.md)
- [Grokking Deep Reinforcement Learning notebooks (original and annotated)](./docs/deep-reinforcement-learning/notebooks/README.md)

### Library

- [AI Engineering](./docs/ai-engineering/README.md)
- [Hermes](./docs/hermes/README.md)
- [OpenClaw](./docs/openclaw/README.md)
- [9router](./docs/9router/README.md)
- [RTK](./docs/rtk/README.md)
- [Caveman](./docs/caveman/README.md)
- [Model Providers - APIs](./docs/model-provider-apis/README.md)
- [LLM Context Management](./docs/llm-context-management/README.md)
- [Prompt Engineering](./docs/prompt-engineering/README.md)
- [Loop Engineering](./docs/loop-engineering/README.md)
- [Graph Engineering](./docs/graph-engineering/README.md)
- [Harness Engineering](./docs/harness-engineering/README.md)
- [CLI Agent Code](./docs/cli-agent-code/README.md)
- Papers
  - [Attention Is All You Need](./docs/papers/attention-is-all-you-need/README.md)

## Skills

- *<https://agentskills.io/>*
- *<https://skills.sh/>*
- *<https://skillsmp.com/>*

---

- [Andrej Karpathy Skills](./skills/andrej-karpathy-skills/README.md)
- [Caveman](./skills/caveman/README.md)
- [Humanizer](./skills/humanizer/README.md)
- [Vercel Agent Skills](./skills/vercel-agent-skills/README.md)
- [Hermes GitHub Backup](./skills/hermes-github-backup/SKILL.md)
- [TOEFL iBT Skill](./skills/toefl-ibt-skill/skills/toefl-2026/SKILL.md)

## Prompts

- [Video Tutorial Learning](./prompts/video-tutorial-learning/prompt.md)
- [README Doc Generator](./prompts/readme-doc-generator/prompt.md)
- [Unit & Integration Tests](./prompts/unit-integration-tests/prompt.md)
- [Practical Unit & Integration Tests](./prompts/practical-unit-integration-tests/prompt.md)
- [Resume ATS Checker](./prompts/resume-ats-checker/prompt.md)
- [Learning Prompts Collection](./prompts/learning-prompts-collection/prompt.md)
- [CS Tutor - Tech Stacks](./prompts/cs-tutor-tech-stacks/prompt.md)
- [Cheatsheet Generator](./prompts/cheatsheet-generator/prompt.md)
- [Absolute Mode](./prompts/absolute-mode/prompt.md)

## Agents

## VS Code

- Copilot
- Cline
- Continue

### Hermes

- [Hermes GitHub Backup - `backup.sh`](./agents/hermes/skill/hermes-backup-github/backup.sh)

### OpenClaw

- <https://mosioc.github.io/blog/16-openclaw/>

## CLI Code

Claude code, Gemini CLI, Qwen Code, Mistral Vibe, etc.

- Qwen Code
- Mistral Vibe

## MCP Servers

- GitHub MCP Server

### Host

- github pages
- cloudflare pages & workers
- google apps scripts

## Preview the documentation site

Install the Pages dependencies in a Python 3.13 environment and start MkDocs.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-pages.txt
python -m mkdocs serve
```

Open <http://127.0.0.1:8000/>. To check a production build locally, run
`python -m mkdocs build --strict`. GitHub Actions uses the same command and
publishes `_site/` to GitHub Pages from `main`.

Markdown files live under `docs/`. To add a translated chapter, place the
English and Persian files under `docs/deep-reinforcement-learning/en/` and
`docs/deep-reinforcement-learning/fa/` with the same filename. The site links
matching chapters automatically. Notebook pages show their saved output and link
back to the Jupyter source.
