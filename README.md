# IF — Agents, System Prompts & Active Skills Backup

Sanitized backup of live LobeHub agents, system prompts, and actively used skills (device IDs, user IDs, and credentials omitted).

## Layout

- `prompts/` — Markdown system prompts for `IF` and all specialist subagents
- `agents/` — Sanitized LobeHub agent configurations (model, provider, plugins, effort)
- `skills/` — Actively used skills only (Expo, Go/Rust/Python/TypeScript, React, PDF/Excel, grilling/domain-modeling, powerlifting domain skills, and active LobeHub skills)

## Agents (25)

- `data-analyst-agy` (`antigravity` / `deepseek-flash`) — [config](agents/data-analyst-agy.json) · [prompt](prompts/data-analyst-agy.md)
- `data-analyst-codex` (`codex` / `gpt-6.1-terra`) — [config](agents/data-analyst-codex.json) · [prompt](prompts/data-analyst-codex.md)
- `deep-researcher-agy` (`antigravity` / `deepseek-flash`) — [config](agents/deep-researcher-agy.json) · [prompt](prompts/deep-researcher-agy.md)
- `deep-researcher-codex` (`codex` / `gpt-6.1-terra`) — [config](agents/deep-researcher-codex.json) · [prompt](prompts/deep-researcher-codex.md)
- `explore-agy` (`antigravity` / `deepseek-flash`) — [config](agents/explore-agy.json) · [prompt](prompts/explore-agy.md)
- `explore-codex` (`codex` / `gpt-6-luna`) — [config](agents/explore-codex.json) · [prompt](prompts/explore-codex.md)
- `general-purpose-agy` (`antigravity` / `deepseek-flash`) — [config](agents/general-purpose-agy.json) · [prompt](prompts/general-purpose-agy.md)
- `general-purpose-codex` (`codex` / `gpt-6-luna`) — [config](agents/general-purpose-codex.json) · [prompt](prompts/general-purpose-codex.md)
- `human-writer` (`antigravity` / `deepseek-flash`) — [config](agents/human-writer.json) · [prompt](prompts/human-writer.md)
- `IF` (`antigravity` / `deepseek-flash`) — [config](agents/if.json) · [prompt](prompts/if.md)
- `Lobe AI` (`antigravity` / `gemini-4-hydrogen`) — [config](agents/lobe-ai.json) · [prompt](prompts/lobe-ai.md)
- `plan-agy` (`antigravity` / `deepseek-flash`) — [config](agents/plan-agy.json) · [prompt](prompts/plan-agy.md)
- `plan-codex` (`codex` / `gpt-6.2-sol`) — [config](agents/plan-codex.json) · [prompt](prompts/plan-codex.md)
- `powerlifting-coach-agy` (`antigravity` / `deepseek-flash`) — [config](agents/powerlifting-coach-agy.json) · [prompt](prompts/powerlifting-coach-agy.md)
- `powerlifting-coach-codex` (`codex` / `gpt-6-luna`) — [config](agents/powerlifting-coach-codex.json) · [prompt](prompts/powerlifting-coach-codex.md)
- `proofreader-agy` (`antigravity` / `deepseek-flash`) — [config](agents/proofreader-agy.json) · [prompt](prompts/proofreader-agy.md)
- `proofreader-codex` (`codex` / `gpt-6-luna`) — [config](agents/proofreader-codex.json) · [prompt](prompts/proofreader-codex.md)
- `security-review-agy` (`antigravity` / `deepseek-flash`) — [config](agents/security-review-agy.json) · [prompt](prompts/security-review-agy.md)
- `security-review-codex` (`codex` / `gpt-6.2-sol`) — [config](agents/security-review-codex.json) · [prompt](prompts/security-review-codex.md)
- `simplify-agy` (`antigravity` / `deepseek-flash`) — [config](agents/simplify-agy.json) · [prompt](prompts/simplify-agy.md)
- `simplify-codex` (`codex` / `gpt-6.2-sol`) — [config](agents/simplify-codex.json) · [prompt](prompts/simplify-codex.md)
- `structured-extractor-agy` (`antigravity` / `deepseek-flash`) — [config](agents/structured-extractor-agy.json) · [prompt](prompts/structured-extractor-agy.md)
- `structured-extractor-codex` (`codex` / `gpt-6-luna`) — [config](agents/structured-extractor-codex.json) · [prompt](prompts/structured-extractor-codex.md)
- `web-reader-agy` (`antigravity` / `deepseek-flash`) — [config](agents/web-reader-agy.json) · [prompt](prompts/web-reader-agy.md)
- `web-reader-codex` (`codex` / `gpt-6-luna`) — [config](agents/web-reader-codex.json) · [prompt](prompts/web-reader-codex.md)

## Skills (26)

- `docs-drift-editor`
- `docx`
- `domain-modeling`
- `expo-animation`
- `expo-data-fetching`
- `expo-design-system`
- `expo-dev-client`
- `expo-native-ui`
- `expo-router`
- `expo-ui`
- `golang-code-style`
- `golang-pro`
- `grill-me`
- `grill-with-docs`
- `grilling`
- `match-my-writing-style`
- `pdf`
- `powerlifting-math`
- `powerlifting-stats`
- `pptx`
- `python-pro`
- `react-specialist`
- `rust-best-practices`
- `rust-engineer`
- `typescript-pro`
- `xlsx`
