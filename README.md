# Hasunoha Labo Research

English · [日本語](README.ja.md)

We build software in Ishigaki, Japan, where we work with children and families. This repository contains small, runnable parts of four projects in development. You can test a simulation rule, change a map or check a published result without installing a game or sharing personal data.

## Project source code and setup

[goccha-v2](https://github.com/Hasunoha-Labo/goccha-v2) · [World Studio](https://github.com/Hasunoha-Labo/world-studio) · [FTL-Agent](https://github.com/Hasunoha-Labo/ftl-agent) · [Typo IME](https://github.com/Hasunoha-Labo/typo-ime)

## Choose an experiment

| Project | Question | Run from the repository root |
| --- | --- | --- |
| [goccha-v2](goccha-v2/) | What should a resident do after an interruption? | `rustc --edition 2024 --test goccha-v2/check.rs -o resident-tests && ./resident-tests` |
| [World Studio](world-studio/) | When do two equally short paths lead to different choices? | `node --test world-studio/check.js` |
| [FTL-Agent](ftl-agent/) | How do actions taken while paused affect reinforcement learning? | `python3 ftl-agent/check.py` |
| [Typo IME](typo-ime/) | How often does a mistyped phrase yield the intended Japanese reading? | `python3 typo-ime/check.py` |

Clone this repository or download its ZIP and open a terminal in the extracted directory. Each row needs only its own runtime. We tested Rust 1.94, Node.js 26 and Python 3.15 on macOS. The examples use only standard libraries. Each project page identifies the source revision, expected output and limitations.

## What we want to test next

Can AI add a new rule to a working game without breaking the rest, quickly enough for the child who asked for it to try it in the same session? One example is a bridge that falls when a heavy cart crosses it, placed, tested and undone with a single switch. The change has to work in the Rust simulation, the Godot client and the World Studio editor.

If we gain access to GPT-Ada, our staff would run it and check each build before a child tries it. We would start with fictional requests and simulated switch input. GPT-Ada and current coding agents would get the same unseen tasks, code, tools and time, with repeated trials. We would count:

- results that pass hidden tests and staff review before the deadline without manual fixes
- existing behaviors broken
- disagreements between editor and game
- minutes of staff review

None of this has started. The results in this repository come from our existing projects. Whether such changes help a child take part is a separate question to explore with them.

## Scope and contact

This repository contains selected code, tests and aggregates. It omits full applications, game assets, model weights and individual input records. For questions about a result, include the project name, revision and command you ran. Please leave out personal and support information.

[Hasunoha Labo](https://github.com/Hasunoha-Labo) · [Research email](mailto:research@hasunoha-labo.com)
