# PELE Code-Gated Agent Harness

Open-source agent harness for **Google - Agent Harness on Physical-Engineering's Last Exam (PLE)**.

## Architecture
1. **Workspace Manifest Indexing:** Catalogs all project drawings, PDFs, spreadsheets, and IFC/CAD artifacts before reasoning.
2. **Revision Authority Resolver (`verifiers/deterministic_gates.py`):** Enforces engineering document precedence (`Preliminary < Permit < Bid < IFC < Field_Directive < RFI_Response < Addendum < AHJ_Letter`).
3. **Closed-Form Discipline Verifiers:** Deterministic hard-gate checks for Structural (AISC 360), Electrical (NEC 2023), Mechanical (ASHRAE 90.1), and Civil bearing capacity.
4. **Protocol-Safe WebSocket Server (`serve.py`):** Binds to `0.0.0.0:$PORT` with timeout protection and guaranteed `done`/`error` frames.

## Stage-1 Verification Commands
```bash
uv run python -m kit check
uv run python -m kit artifacts
```
