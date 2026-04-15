# M1 Core Engine Notes

## Scope

M1 delivers a UI-independent domain core for MeSeq:

- 24h to 360 degree time mapping
- explicit session state transitions
- event-driven communication points
- local JSON based persistence with validation
- recovery from the latest valid snapshot

## Design Choices

- Python standard library only for the first baseline
- pure domain modules under `src/meseq`
- `CoreEngine` as the stable public entry point for future UI modules
- `BaseFeature` as the extension seam for new habit annotations

## Next M2 Handoff

Renderer and UI layers should rely on:

- `CoreEngine.get_daily_sequence()`
- `CoreEngine.get_current_state()`
- `TimeMapper.segment_to_arc()`
- engine events emitted through `EventBus`
