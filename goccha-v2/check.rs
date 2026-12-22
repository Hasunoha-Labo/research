// Standalone tests for the resident planner. The host supplies positions.
mod residents;
use residents::{Daily, Phase, Round, Routine, Stop, Turn, plan};
type Point = (i32, i32);

fn resident() -> Routine {
    Routine {
        name: "visitor".into(),
        round: Some(Round {
            stops: vec![
                Stop {
                    place: (1, 0),
                    stay_ticks: 4,
                },
                Stop {
                    place: (2, 0),
                    stay_ticks: 2,
                },
            ],
            end: (0, 0),
            daily: None,
            retry_ticks: 3,
            at: 0,
            arrived_at: None,
            phase: Phase::Standing,
        }),
    }
}

fn step(routine: &mut Routine, tick: u64, position: Point) -> Option<Point> {
    let decision = plan(Turn {
        routine,
        tick,
        position,
    })?;
    *routine = decision.routine;
    decision.destination
}

#[test]
fn interruption_keeps_the_original_departure_time() {
    let mut r = resident();
    assert_eq!(step(&mut r, 0, (0, 0)), Some((1, 0)));
    assert_eq!(step(&mut r, 1, (1, 0)), None);
    r.interrupt();
    assert_eq!(step(&mut r, 2, (1, 1)), Some((1, 0)));
    assert_eq!(step(&mut r, 3, (1, 0)), None);
    assert_eq!(step(&mut r, 4, (1, 0)), None);
    assert_eq!(step(&mut r, 5, (1, 0)), Some((2, 0)));
    assert_eq!(step(&mut r, 6, (2, 0)), None);
    assert_eq!(step(&mut r, 8, (2, 0)), Some((0, 0)));
}

#[test]
fn blocked_resident_waits_before_requesting_a_new_route() {
    let mut r = resident();
    let mut orders = vec![];
    for t in 0..=186 {
        if step(&mut r, t, (0, 0)).is_some() {
            orders.push(t);
        }
        if t == 6 {
            assert_eq!(r.round.as_ref().unwrap().phase, Phase::Blocked { since: 6 });
        }
    }
    assert_eq!(orders, [0, 3, 186]);
}

#[test]
fn missed_days_do_not_generate_extra_rounds() {
    let mut r = resident();
    let round = r.round.as_mut().unwrap();
    round.at = round.stops.len();
    round.arrived_at = Some(9);
    round.daily = Some(Daily {
        departure_tick: 10,
        day_ticks: 10.try_into().unwrap(),
    });
    assert_eq!(step(&mut r, 33, (0, 0)), Some((1, 0)));
    assert_eq!(r.round.unwrap().daily.unwrap().departure_tick, 40);
}
