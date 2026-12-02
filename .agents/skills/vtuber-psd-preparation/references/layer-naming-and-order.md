# Layer Naming and Order

Use stable names: `Group_Component_Side_State_Variant`, for example `Eyes_Iris_L_Neutral` or `Hair_Bangs_Front`. Keep names readable and ASCII-safe where target importers have uncertain Unicode behavior. Do not encode undocumented parameter semantics in names.

Recommended top-level groups (tailor to actual design): `00_Guide`, `01_Accessories_Front`, `02_Hair_Front`, `03_Face_Features`, `04_Face`, `05_Hair_Mid`, `06_Neck`, `07_Clothing_Front`, `08_Body`, `09_Clothing_Back`, `10_Hair_Back`, `11_Reference` (hidden/non-export). Within groups, order follows visible compositing and movement dependencies. Record exact target-specific ordering separately; importers may interpret order differently.

Naming conventions:
- Left/right always refer to the character’s anatomical side; state this once in the manifest.
- Expression states are named explicitly and never share a layer name with a neutral component.
- Reconstructed pixels are indicated in metadata or name suffix only if target naming limits permit; keep a provenance manifest regardless.
- Empty helper/mask layers are permitted only when functional, named and documented; never for layer-count inflation.
