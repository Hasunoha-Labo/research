# goccha-v2 · Resident schedules

English · [日本語](README.ja.md) · [All projects](../README.md)

We are developing [goccha-v2](https://github.com/Hasunoha-Labo/goccha-v2) as a voxel simulation adventure built around a world model. The simulation tracks changes to places and their inhabitants over time. This example isolates one decision a resident makes on a trip through town.

## What happens after an interruption?

A resident reaches a stop at tick 1 and plans to stay for four ticks. At tick 2 an interruption takes them away. They return at tick 3. Should they leave at tick 5 or tick 7?

The planner keeps the first arrival time. At tick 5 it requests a route to the next stop. The game handles movement separately. In this test we supply the resident's position directly, so we can check the decision without running the renderer or the pathfinder.

## Run the tests

From the repository root, with Rust 1.94 and no external crates, run

```sh
rustc --edition 2024 --test goccha-v2/check.rs -o resident-tests
./resident-tests
```

Expect three passing tests. In [check.rs](check.rs), change the first stop's `stay_ticks` from 4 to 5 and rerun both commands. The tick 5 assertion should fail because departure moves to tick 6. Restore the original value after the experiment.

| Scenario | Expected behavior |
| --- | --- |
| Interrupted visit | Returning to the stop preserves the original departure time. |
| Blocked route | With a retry interval of three ticks, the resident requests movement at ticks 0, 3 and 186. |
| Missed days | At tick 33, the next daily departure moves from tick 10 to tick 40. Missed rounds do not queue up. |

[residents.rs](residents.rs) is the resident planner from `crates/sim/residents/src/lib.rs` at goccha-v2 revision `9180c26c`. The three tests are standalone examples written for this repository. They cover scheduling decisions only. [World Studio](../world-studio/) shows a separate part of the development process.
