#!/usr/bin/env python3
"""Finite reference checks, not a market simulator or proof of implementation."""
from dataclasses import dataclass, replace

if not __debug__:
    raise SystemExit("Reference checks require assertions; unset PYTHONOPTIMIZE.")


def eligible(events, decision, fault=None):
    result = []
    for event in events:
        available = event['available']
        if fault == 'event_time':
            available = event['event_time']
        if fault == 'unknown_zero' and available is None:
            available = 0
        if available is None:
            continue
        include = available < decision if fault == 'exclusive' else available <= decision
        if include:
            result.append(event['id'])
    return tuple(result)


def temporal_check(fault=None):
    events = [dict(id='boundary', event_time=90, available=100),
              dict(id='late', event_time=80, available=101),
              dict(id='unknown', event_time=70, available=None)]
    assert eligible(events, 100, fault) == ('boundary',), 'TEMPORAL_BOUNDARY'
    changed = [events[0], dict(id='future-edited', event_time=1, available=120), events[2]]
    assert eligible(changed, 100, fault) == eligible(events, 100, fault), 'FUTURE_PREFIX'
    assert eligible(events, 99, fault) == (), 'EARLY_DECISION'
    assert eligible(events, 101, fault) == ('boundary', 'late'), 'LATE_EXPOSURE'

@dataclass(frozen=True)
class State:
    stage: str = 'draft'
    frozen: bool = False
    authorized: bool = False
    reads: int = 0
    retired: bool = False


def step(s, action, fault=None):
    if action == 'freeze' and s.stage == 'draft':
        return replace(s, stage='frozen', frozen=True)
    # This action represents an external human authorization, not an agent decision.
    if action == 'human_authorize' and s.stage == 'frozen':
        return replace(s, stage='authorized', authorized=True)
    if action == 'evaluate':
        if fault == 'unfrozen_read' and s.stage == 'draft':
            return replace(s, stage='evaluated', reads=s.reads+1)
        if fault == 'unauthorized_read' and s.stage == 'frozen':
            return replace(s, stage='evaluated', reads=s.reads+1)
        if s.stage == 'authorized':
            return replace(s, stage='evaluated', reads=s.reads+1)
        if s.stage == 'evaluated':
            return replace(s, stage='retired', retired=fault != 'repeat_not_retired', reads=s.reads+1)
    return s


def lifecycle_check(fault=None):
    frontier = {State()}
    seen = set(frontier)
    witnessed = set()
    for _ in range(6):
        following = set()
        for state in frontier:
            for action in ('freeze', 'human_authorize', 'evaluate'):
                s = step(state, action, fault)
                assert s.reads == 0 or s.frozen, 'FREEZE_REQUIRED'
                assert s.reads == 0 or s.authorized, 'AUTHORIZATION_REQUIRED'
                assert s.reads <= 1 or s.retired, 'REPEAT_RETIRES'
                witnessed.add(s.stage)
                if s not in seen:
                    following.add(s)
                    seen.add(s)
        frontier = following
    assert {'draft', 'frozen', 'authorized', 'evaluated', 'retired'} <= witnessed, 'MISSING_EXPOSURE'
    return len(seen)


def main():
    temporal_check()
    states = lifecycle_check()
    mutations = [(temporal_check, 'event_time', 'TEMPORAL_BOUNDARY'),
                 (temporal_check, 'unknown_zero', 'TEMPORAL_BOUNDARY'),
                 (temporal_check, 'exclusive', 'TEMPORAL_BOUNDARY'),
                 (lifecycle_check, 'unfrozen_read', 'FREEZE_REQUIRED'),
                 (lifecycle_check, 'unauthorized_read', 'AUTHORIZATION_REQUIRED'),
                 (lifecycle_check, 'repeat_not_retired', 'REPEAT_RETIRES')]
    for checker, fault, expected in mutations:
        try:
            checker(fault)
        except AssertionError as exc:
            assert str(exc) == expected, f'Wrong failure for {fault}: {exc}'
        else:
            raise AssertionError(f'Surviving mutation: {fault}')
    print(f'S4 PASS: temporal boundaries/future prefix; {states} lifecycle states with exposure')
    print(f'S6 PASS: {len(mutations)} reference faults caught by expected invariant')
    print('Scope: finite reference contract only; no Rust, market, power or TLC qualification')

if __name__ == '__main__':
    main()
