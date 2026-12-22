# World Studio · Route selection

English · [日本語](README.ja.md) · [All projects](../README.md)

World Studio is a development environment for [goccha-v2](../goccha-v2/). We are also building it so that newcomers can take part in game development. A creator can shape the terrain, place a building, ask a friend to explore it and revise the design after seeing where the friend walked.

## Change a route by editing the ground

The first test in [check.js](check.js) uses a three-by-three map. Read cell numbers from left to right, starting at zero. The visitor starts at 3 and wants to reach 5. Cell 4 is blocked.

```text
Cell IDs       Before       After
0 1 2          . . .        = = =
3 4 5          S # G        S # G
6 7 8          = + =        = . =
```

Here `.` means grass, `=` road and `+` paving. The two detours take four steps each. The planner prefers roads and paving when paths are equally short.

- Before the edit the route is `3 → 6 → 7 → 8 → 5`.
- After the edit the route is `3 → 0 → 1 → 2 → 5`.

## Run the tests

From the repository root with Node.js 26, run

```sh
node --test world-studio/check.js
```

Expect five passing tests covering the edit above, a shorter grass route, map boundaries, a visitor already at the goal and a blocked goal. No packages or browser are required.

[pathfind.js](pathfind.js) wraps the editor's `pathfind` function from `world/sandbox.js` at revision `38a790c`. The tests supply terrain and passability. The original search window extends up to 24 cells beyond the rectangle between the endpoints. A path outside that window can be missed. These examples do not simulate a person's choices or measure learning.
