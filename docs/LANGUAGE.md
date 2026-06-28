# GoGreg Language Seed

GoGreg is an experimental truth-oriented language seed.

## Current syntax

```greg
domain Scuba
light 800 lux underwater

machine Dive {
    state Surface
    state Descent
    state Bottom
    state Ascent
    state SafetyStop
    state Surfaced

    Surface -> Descent
    Descent -> Bottom
    Bottom -> Ascent
    Ascent -> SafetyStop when depth < 20 feet
    SafetyStop -> Surfaced
}
```

## Concepts

- `domain`: optional application domain
- `light`: optional light-meter truth stream
- `machine`: state-machine declaration
- `state`: legal state
- `A -> B`: legal transition
- `when`: transition condition
