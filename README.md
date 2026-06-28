# GoGreg

A tiny playable seed for a **truth-oriented state-machine language**.

GoGreg is an experimental language/tooling idea where programs model:

- truth
- state
- transitions
- domains
- sensor streams
- light-meter data
- eventually units, frames, flows, and effects

This repo is intentionally small so people can clone it and start playing immediately.

## Try it locally

```bash
git clone <your-repo-url> gogreg
cd gogreg
./bin/gregc examples/scuba.greg --check
./bin/gregc examples/scuba.greg --ir
./bin/gregc examples/scuba.greg --emit-swift
./bin/gregc examples/scuba.greg --dot
```

## Open the visual playground

```bash
cd gogreg
python3 -m http.server 8000
```

Then open:

```text
http://localhost:8000/web/
```

You can also open `web/index.html` directly in a browser.

## Example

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
    state LowVisibility

    Surface -> Descent
    Descent -> Bottom
    Bottom -> Ascent
    Ascent -> SafetyStop when depth < 20 feet
    SafetyStop -> Surfaced
    Bottom -> LowVisibility when light < 100 lux
}
```

## What `gregc` does today

- Parses `.greg` files
- Validates state transitions
- Emits Truth IR JSON
- Emits Swift seed code
- Emits Graphviz DOT
- Handles basic domain/light-meter declarations

## Run tests

```bash
python3 -m pip install pytest
pytest -q
```

## Project layout

```text
bin/gregc                 CLI compiler seed
examples/                 Playable .greg examples
web/index.html            Local browser playground
tests/                    Pytest tests
docs/LANGUAGE.md          Current language sketch
.github/workflows/ci.yml  GitHub Actions CI
```

## Roadmap

- v011: better parser and error messages
- v012: syntax highlighting
- v013: Graphviz/SVG export in CLI
- v014: sensor sample streams
- v015: TypeScript or Swift native playground
- v020: real Truth IR module
- v030: LLVM experiment

## Motto

Truth at the root.  
State in the open.  
Flow with lineage.  
Safety by construction.
