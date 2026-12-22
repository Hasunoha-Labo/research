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

One idea is a version of World Studio that lets a creator select tiles with a single switch. The creator should still be able to build a route, test it and undo an edit. The current example tests route selection only.

If we gain access to GPT-Ada, we would like to try more control designs in the same development time. We would compare them with our current coding tools on the same tasks, tracking which edits remain possible, unintended edits and staff review time. The results here come from our existing projects. Whether an adaptation helps a child participate is a separate question to explore with them.

## Scope and contact

This repository contains selected code, tests and aggregates. It omits full applications, game assets, model weights and individual input records. For questions about a result, include the project name, revision and command you ran. Please leave out personal and support information.

[Hasunoha Labo](https://github.com/Hasunoha-Labo) · [Research email](mailto:research@hasunoha-labo.com)
