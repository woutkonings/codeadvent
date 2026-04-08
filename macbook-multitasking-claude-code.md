# Multitasking Development on MacBook with Claude Code

## 1. Claude Code Parallel Sessions

### Git Worktrees (Recommended)

The most powerful feature for parallel development on the same project:

```bash
claude --worktree feature-auth      # Session 1: isolated branch
claude --worktree feature-payments  # Session 2: isolated branch
claude --worktree bugfix-123        # Session 3: isolated branch
```

Each worktree gets its own directory and branch, preventing file conflicts between sessions. This solves the core problem of two Claude sessions editing the same file simultaneously.

### Subagents

Delegate specialized tasks from within a session:

- Run in foreground or background
- Return results to the parent session
- Don't fill up the main conversation context
- Lighter weight and cheaper than full parallel sessions

### Agent Teams (Experimental)

Enable with `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`:

- Multiple independent Claude Code sessions coordinate as a team
- One session is the "lead" managing the team
- Teammates work independently with direct inter-agent messaging
- Shared task list for coordination
- Use cases: parallel code review (security + performance + tests), competing hypothesis debugging, cross-layer coordination

## 2. Claude Code Across Platforms

| Platform | Multitasking Strength |
|----------|----------------------|
| **CLI** | Most flexible: tmux panes, scripting, `claude -p` for one-shots, piping |
| **Desktop App** | Sidebar with all sessions, visual diffs, live preview servers, Dispatch from phone |
| **VS Code Extension** | Multiple conversations in one window, session picker |
| **Web App (claude.ai/code)** | Cloud execution, scheduled recurring tasks, runs 24/7 independent of your machine |

## 3. macOS Window Management

| Tool | Type | Best For |
|------|------|----------|
| **Rectangle** (free) | Manual tiling | Keyboard-driven snapping to halves/thirds/quarters. Most popular among devs. |
| **Amethyst** (free) | Auto tiling | i3/xmonad-like automatic tiling. Steeper learning curve, very efficient. |
| **Raycast** (free tier) | Launcher + tiling | Spotlight replacement with window management, clipboard history, snippets. |
| **yabai + skhd** | Full tiling WM | Most powerful option (requires SIP disable). i3-like experience on Mac. |
| **Stage Manager** (built-in) | Grouping | Window groups on the left side. Better for casual use than dense dev work. |

**Tip:** In System Settings > Desktop & Dock > Mission Control, disable "Automatically rearrange Spaces based on most recent use" to keep your desktops in a fixed order.

## 4. Terminal Setup

### Terminal Emulator: iTerm2

- Split panes natively (no tmux needed for simple layouts)
- Hotkey window: drop-down terminal via a global keyboard shortcut
- Native tmux integration mode (`tmux -CC`)
- Profiles for different project contexts
- Alternatives: Kitty (GPU-accelerated), WezTerm (Lua-configurable), Warp (AI-integrated), Alacritty (minimal)

### Terminal Multiplexer: tmux

```
+----------------------------+------------------+
|                            | Claude Code      |
|     Code Editor            | (main session)   |
|     (VS Code / Neovim)     |------------------|
|                            | Shell / Git      |
|                            | (manual cmds)    |
+----------------------------+------------------+
```

Key benefits:
- **Sessions**: Keep Claude Code running in a detached session; reattach from anywhere
- **Panes**: Split terminal into Claude Code pane + shell pane + logs pane
- **Windows**: Separate logical contexts (frontend vs backend)
- **Persistence**: Pair with tmux-resurrect or tmux-continuum to survive reboots

Alternative: **Zellij** - modern Rust-based multiplexer with a more discoverable UI.

## 5. Multiple macOS Desktops (Spaces)

Organize by context to reduce mental switching:

- **Desktop 1**: Code editor (VS Code, Neovim, JetBrains)
- **Desktop 2**: Terminal(s) with Claude Code sessions
- **Desktop 3**: Browser (docs, PRs, Stack Overflow)
- **Desktop 4**: Communication (Slack, email)

Tips:
- Use `Ctrl+Left/Right` to switch between desktops
- Assign apps to fixed desktops: right-click dock icon > Options > Assign To
- Set direct keyboard shortcuts in System Settings > Keyboard > Shortcuts > Mission Control
- Enable "Displays have separate Spaces" if using an external monitor

## 6. Practical Claude Code Tips

- **Name sessions**: `claude -n auth-refactor` for easy identification and resumption
- **Resume sessions**: `claude --resume` or `/resume` to pick up where you left off
- **Compress context**: `/compact` when conversations get long
- **One-shot queries**: `git diff | claude -p "review this diff"` without entering interactive mode
- **Monitor costs**: `/cost` to track token usage (multiple sessions multiply API costs)
- **Use subagents first** before full parallel sessions (cheaper and lighter)
- **Shared context**: Keep a `PLAN.md` file that Claude can read/update across sessions
- **Scheduled tasks**: Use the web app to schedule recurring tasks (PR reviews, audits) that run on cloud infrastructure

## 7. Recommended MacBook Setup

1. **Rectangle** or **Amethyst** for window tiling
2. **iTerm2** with **tmux** for terminal management and session persistence
3. **Multiple macOS Spaces** for context separation
4. **Claude Code `--worktree`** for parallel development on the same repo
5. Dedicated terminal pane for Claude Code alongside your editor
6. **Raycast** for quick app/file/command launching

**Core principle:** Reduce context-switching friction. Every action should be one keypress away.
