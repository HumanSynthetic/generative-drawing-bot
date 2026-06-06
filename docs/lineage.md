# Lineage

## Historical Source Family

This reconstruction is based primarily on:

- `E:\7k data\ookooko\HS0drawingPluginNEW.py`

Supporting lineage context came from:

- `E:\7k data\ookooko\HS0drawingPlugin.py`
- `E:\7k data\ookooko\HS0v5draw.py`
- `E:\7k data\ookooko\drawedittest.py`

## Public Mapping

### Generative Drawing Core

Historical sources:

- `HS0drawingPluginNEW.py`
- `HS0drawingPlugin.py`

Public targets:

- `src/behaviors.py`
- `src/generator.py`

Public emphasis:

- forward movement that drifts toward target values
- changing rotation values
- evolving pen width
- evolving RGB color channels
- optional line-trace behaviors

### Session-Based Rendering

Historical sources:

- `drawtime`
- `timedrawing`
- `drawstart` handling in the connected variant

Public targets:

- `src/generator.py`
- `src/cli.py`

Public emphasis:

- bounded generation runs
- reproducible seeded sessions

### Export Pipeline

Historical sources:

- postscript-to-image conversion in `HS0drawingPluginNEW.py`
- output folder moves and edited-output paths

Public targets:

- `src/export.py`

Public emphasis:

- file export as a first-class outcome
- safe portable formats instead of machine-local conversion steps

## Excluded Historical Layers

- Instagram login and posting in `HS0drawingPlugin.py` and `HS0v5draw.py`
- desktop editing control in `drawedittest.py`
- hardcoded machine-local path structure

These are lineage evidence, not public repo material.
