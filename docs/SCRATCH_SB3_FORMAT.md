# Scratch 3.0 (`.sb3`) File Format Specification

This document summarizes the verified technical structure of native Scratch 3.0 (`.sb3`) project archives, based on the official `scratch-vm` serialization (`src/serialization/sb3.js`), `scratch-parser` (`sb3_schema.json`), and Scratch Wiki documentation.

---

## 1. Archive Packaging

An `.sb3` file is a standard **ZIP archive** (`.zip` renamed to `.sb3`) containing:

1. **`project.json`** at the root of the archive — defines the entire project structure, targets, scripts, variables, lists, broadcasts, monitors, and metadata.
2. **Asset files** at the root of the archive — raw media files (`.svg`, `.png`, `.jpg`, `.wav`, `.mp3`) named by their **MD5 hex digest + extension** (e.g., `b7853f557e4426412e64bb3da6531a99.svg`).

---

## 2. Top-Level `project.json` Structure

```json
{
  "targets": [ ],
  "monitors": [ ],
  "extensions": [ ],
  "meta": {
    "semver": "3.0.0",
    "vm": "0.2.0",
    "agent": "HEALTHLAB-Builder/1.0"
  }
}
```

| Field | Requirement | Description |
| :--- | :--- | :--- |
| `targets` | **Required** | Array of Target objects. Index `0` **must** be the Stage (`isStage: true`); subsequent elements are Sprites (`isStage: false`). |
| `monitors` | **Required** (can be `[]`) | Array of stage monitor objects (visible variable/list/reporter HUDs). |
| `extensions` | **Required** (can be `[]`) | Array of extension ID strings used by the project (e.g., `["pen"]`). Empty `[]` when only core Scratch blocks are used. |
| `meta` | **Required** | Authoring metadata (`semver`, `vm`, `agent`). `semver` is `"3.0.0"`. *Unresolved: exact minimum `vm`/`agent` string validation by the current Scratch Web Editor — we will test this in Phase 4.* |

---

## 3. Stage and Sprite Targets

Every entry in `targets` shares core properties, plus Stage-specific or Sprite-specific properties.

### Core Target Properties (Stage & Sprites)

| Field | Requirement | Type | Description |
| :--- | :--- | :--- | :--- |
| `isStage` | **Required** | `boolean` | `true` for the Stage (only one, at index 0); `false` for Sprites. |
| `name` | **Required** | `string` | `"Stage"` for the Stage; unique sprite name for each Sprite. |
| `variables` | **Required** | `object` | Map of `variable_id -> [name, initial_value]` (or `[name, value, true]` for cloud variables). Global variables live on the Stage. |
| `lists` | **Required** | `object` | Map of `list_id -> [name, [item1, item2, ...]]`. Global lists live on the Stage. |
| `broadcasts` | **Required** | `object` | Map of `broadcast_id -> message_name` (typically stored on the Stage). |
| `blocks` | **Required** | `object` | Dictionary mapping unique `block_id` strings to Block objects. |
| `comments` | **Required** (can be `{}`) | `object` | Dictionary of workspace comments keyed by comment ID. |
| `currentCostume` | **Required** | `number` | 0-based index into `costumes` for the active backdrop/costume. |
| `costumes` | **Required** | `array` | Non-empty array of Costume objects (at least 1 backdrop on Stage, at least 1 costume on each Sprite). |
| `sounds` | **Required** (can be `[]`) | `array` | Array of Sound objects. |
| `volume` | **Required** | `number` | Audio volume (`0` to `100`, default `100`). |
| `layerOrder` | **Required** | `number` | Rendering z-order (`0` for Stage, `1..N` for Sprites). |

### Stage-Only Properties

| Field | Requirement | Default / Values |
| :--- | :--- | :--- |
| `tempo` | Optional (standard on Stage) | `60` (BPM) |
| `videoState` | Optional (standard on Stage) | `"off"` (`"on"`, `"off"`, `"flipped"`) |
| `videoTransparency` | Optional (standard on Stage) | `50` |
| `textToSpeechLanguage` | Optional (standard on Stage) | `null` or language code |

### Sprite-Only Properties

| Field | Requirement | Default / Values |
| :--- | :--- | :--- |
| `visible` | **Required** on Sprites | `true` or `false` |
| `x` | **Required** on Sprites | Stage X coordinate (`-240` to `240`) |
| `y` | **Required** on Sprites | Stage Y coordinate (`-180` to `180`) |
| `size` | **Required** on Sprites | Scale percentage (default `100`) |
| `direction` | **Required** on Sprites | Angle in degrees (default `90`) |
| `draggable` | **Required** on Sprites | `false` or `true` |
| `rotationStyle` | **Required** on Sprites | `"all around"`, `"left-right"`, or `"don't rotate"` |

---

## 4. Costumes, Backdrops, and Sounds (Asset References)

Assets are stored at the root of the `.sb3` ZIP using `<md5>.<ext>`.

### Costume / Backdrop Object

Backdrops on the Stage use the exact same `costumes` array schema as Sprite costumes:

```json
{
  "assetId": "b7853f557e4426412e64bb3da6531a99",
  "name": "bedroom_morning",
  "bitmapResolution": 1,
  "md5ext": "b7853f557e4426412e64bb3da6531a99.svg",
  "dataFormat": "svg",
  "rotationCenterX": 240,
  "rotationCenterY": 180
}
```

- **`assetId`** (*Required*): MD5 hex digest of the file's raw bytes.
- **`md5ext`** (*Required*): `"<assetId>.<dataFormat>"` — must match the exact filename inside the `.sb3` ZIP.
- **`dataFormat`** (*Required*): `"svg"`, `"png"`, or `"jpg"`.
- **`rotationCenterX` / `rotationCenterY`** (*Required*): Pivot point in costume coordinates. For a standard `480x360` SVG backdrop, `(240, 180)` centers it on the stage.
- **`bitmapResolution`** (*Optional for SVG, `1` or `2` for bitmaps*): Scale factor for raster images.

### Sound Object

```json
{
  "assetId": "83a9787d4cb6f3b7632b4ddfebf74367",
  "name": "pop",
  "dataFormat": "wav",
  "format": "",
  "rate": 48000,
  "sampleCount": 1123,
  "md5ext": "83a9787d4cb6f3b7632b4ddfebf74367.wav"
}
```

- **`assetId`**, **`name`**, **`dataFormat`** (`"wav"` or `"mp3"`), **`md5ext`**: **Required**.
- **`format`**, **`rate`**, **`sampleCount`**: Standard metadata (Scratch recalculates `rate`/`sampleCount` on load if needed, though writing accurate values from Python's `wave` module is straightforward).

---

## 5. Blocks, Inputs, Fields, and Script Connections

Inside a target's `blocks` dictionary, every key is a unique `block_id` string.

```json
{
  "block_hat_1": {
    "opcode": "event_whenflagclicked",
    "next": "block_say_1",
    "parent": null,
    "inputs": {},
    "fields": {},
    "shadow": false,
    "topLevel": true,
    "x": 100,
    "y": 100
  },
  "block_say_1": {
    "opcode": "looks_sayforsecs",
    "next": null,
    "parent": "block_hat_1",
    "inputs": {
      "MESSAGE": [1, [10, "Time to wash hands!"]],
      "SECS": [1, [4, "2"]]
    },
    "fields": {},
    "shadow": false,
    "topLevel": false
  }
}
```

### Script Root & Connection Rules

- **Starting point (`topLevel`)**: A script root (e.g., a Hat block or standalone stack) has `"topLevel": true`, `"parent": null`, and workspace coordinates `"x"` and `"y"`.
- **Sequential stacking (`next` / `parent`)**: If Block B follows Block A vertically, `A.next = B_id` and `B.parent = A_id`, with `B.topLevel = false` (no `x`/`y`).
- **Nested blocks (C-blocks like `control_if`, `control_repeat`)**: The child stack is referenced in `inputs.SUBSTACK` (e.g., `[2, "first_inner_block_id"]`), and `first_inner_block.parent = container_block_id`.
- **Reporter / Boolean blocks in inputs**: Referenced by block ID in `inputs`, with `reporter_block.parent = host_block_id` and `reporter_block.topLevel = false`.

### `inputs` Array Format

Each entry in `inputs` is:
`[shadow_status, value_or_block_id (, optional_obscured_shadow)]`

- **Shadow status**:
  - `1`: Input has a shadow (default inline primitive or shadow menu block).
  - `2`: No shadow (e.g., `SUBSTACK`, `CONDITION`, or an empty boolean slot).
  - `3`: Shadow is obscured by a snapped reporter block (`[3, "reporter_block_id", [10, "default"]]` or `[3, "reporter_block_id", "shadow_block_id"]`).
- **Primitive value type codes** (when element 1 is an inline array):
  - `4`: Number (`[4, "10"]`)
  - `5`: Positive number
  - `6`: Positive integer
  - `7`: Integer
  - `8`: Angle (`[8, "90"]`)
  - `9`: Color (`[9, "#ff0000"]`)
  - `10`: Text string (`[10, "hello"]`)
  - `11`: Broadcast (`[11, "msg_name", "broadcast_id"]`)
  - `12`: Variable (`[12, "var_name", "var_id"]`)
  - `13`: List (`[13, "list_name", "list_id"]`)

### `fields` Object Format

Used for static dropdowns, variable/list selectors, and broadcast selectors on hat blocks:
```json
"fields": {
  "VARIABLE": ["score", "var_id_1"]
}
```
Format: `[display_label, internal_id_or_null]`. For non-ID dropdowns (e.g., `BROADCAST_OPTION` vs `STYLE` in rotation style), the second element is either the ID (for variables/lists/broadcasts) or `null` (for static string dropdowns).

---

## 6. Monitors

```json
{
  "id": "var_id_1",
  "mode": "default",
  "opcode": "data_variable",
  "params": { "VARIABLE": "Hygiene Score" },
  "spriteName": null,
  "value": 0,
  "width": 0,
  "height": 0,
  "x": 5,
  "y": 5,
  "visible": true,
  "sliderMin": 0,
  "sliderMax": 100,
  "isDiscrete": true
}
```
`spriteName` is `null` for global Stage variables/lists, or the sprite's `name` for local ones.

---

## 7. Unresolved Details to Verify Empirically in Phase 4

1. **Menu Shadow Blocks vs Inline Primitives**: Certain blocks (such as `looks_switchcostumeto`, `looks_switchbackdropto`, `sound_playuntildone`, `event_whenbackdropswitchesto`) use dedicated shadow menu blocks (e.g., `looks_costume` with `shadow: true`) rather than primitive arrays. Exact opcode + field names for every block type we use will be verified against `scratch-vm` / Scratch Web Editor during Phase 4's minimal proof-of-concept test.
2. **Minimum `meta` & `monitors` Acceptance**: Confirm that the official Scratch Web Editor loads our generated `.sb3` cleanly without warnings when `monitors` is empty or populated and `meta.vm` is set.
3. **SVG Viewport & Centering**: Confirm `viewBox="0 0 480 360"` and `rotationCenterX: 240, rotationCenterY: 180` render pixel-accurately on the Scratch Stage.
