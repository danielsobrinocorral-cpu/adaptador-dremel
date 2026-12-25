"""
Soporte Horizontal Modular / Mini-Torno para Dremel 4250 (Bambu Lab A1 - PETG)
==============================================================================
Parametric Build123d assembly derived from calibrated 105 mm photographs
(`lateral.JPG`, `superior.JPG`, `inferior.JPG`, 100.0 mm digital caliper scale)
and verified brass heat-set insert inventory (`brass_inserts_m2_m4_kit.jpg`).

Coordinate System:
  X : longitudinal along twin Ø10 mm rails (0 = Dremel rear, 450 = rear block)
  Y : transverse (0 = spindle axis, -40 = operator/front rail, +40 = back rail)
  Z : vertical above flat workshop base (Z = 0 = top of plywood/steel base)

Authoring Note:
  All structural dimensions and FDM PETG clearances are named constants below.
"""

from pathlib import Path
import os
import math
from build123d import *

# ==============================================================================
# 1. PARAMETROS GLOBALES (MEDIDAS VERIFICADAS Y TOLERANCIAS FDM PETG)
# ==============================================================================

# --- Bancada y guías lineales HTA3D (≤ 20 €) ---
RAIL_LENGTH = 450.0
RAIL_DIA = 10.0
RAIL_R = RAIL_DIA / 2.0
RAIL_Y = 40.0                 # Ejes en Y = ±40.0 mm (separación 80 mm)
Z_RAIL = 18.0                 # Altura del eje de las varillas sobre base Z=0
Z_SPINDLE = 72.0              # Altura del eje de la broca sobre base Z=0

# --- Rodamientos ---
LM10UU_ID = 10.0
LM10UU_OD = 19.0
LM10UU_L = 29.0

B623ZZ_ID = 3.0
B623ZZ_OD = 10.0
B623ZZ_W = 4.0                # 2× apilados = 8.0 mm de guiado giratorio

# --- Dremel 4250 (EZ Twist puesta, medido con 105 mm + calibre 100.0 mm) ---
# Abrazadera delantera C1: cuello cilíndrico EZ Twist (X_dremel = 16..30 mm)
C1_BORE_DIA = 26.8
C1_X_CENTER = 129.0           # Collet tip en X = 129 + 23 = 152.0 mm
C1_CLAMP_W = 14.0             # X = 122..136 mm (libre de tuerca y bloqueo eje)
C1_BASE_W = 22.0              # X = 118..140 mm
C1_SPLIT_GAP = 2.5
C1_BOLT_Y = 21.0              # 2× insertos M4*6*6

# Abrazadera trasera C2: cuerpo central sólido "4250" (X_dremel = 117..139 mm)
C2_X_CENTER = 24.0            # Distancia C1-C2 = 105.0 mm exactos
C2_CLAMP_W = 22.0             # X = 13..35 mm (tras interruptor 107, antes rejilla 148)
C2_BASE_W = 24.0              # X = 12..36 mm
C2_BORE_W = 50.4              # Ancho horizontal (superior.JPG)
C2_BORE_H = 57.6              # Alto vertical (lateral.JPG)
C2_BORE_R = 16.0              # Radio esquinas superelipse/estadio
C2_Z_OFFSET = 1.4             # Centro cuerpo Dremel +1.4 mm sobre eje broca
C2_SPLIT_GAP = 2.5
C2_BOLT_Y = 34.0              # 2× M4*6*6 tapa + 2× M4*6*6 calibración ±2 mm

COLLET_TIP_X = C1_X_CENTER + 23.0  # 152.0 mm

# --- Insertos térmicos de latón reales (kit Brass Hot Melt Nut) ---
M4_6_PILOT_D = 5.4            # M4*6*6 (OD 6 mm, L 6 mm) -> 8 uds usadas / 10
M4_6_PILOT_H = 7.5
M4_4_PILOT_D = 5.4            # M4*4*6 (OD 6 mm, L 4 mm) -> 2 uds usadas / 10
M4_4_PILOT_H = 5.5
M3_6_PILOT_D = 4.4            # M3*6*5 (OD 5 mm, L 6 mm) -> 13 uds usadas / 20
M3_6_PILOT_H = 7.5

# --- Tornillería M6 (husillos X y Z, paso 1.0 mm/vuelta) ---
M6_CLEAR_D = 6.4
M6_NUT_AF = 10.3              # Tuerca hexagonal M6 (entrecaras 10 mm + 0.3 holgura)
M6_NUT_H = 5.4

# --- Tolerancias FDM PETG (Bambu Lab A1, boquilla 0.4 mm) ---
CLR_SLIP_RADIAL = 0.15        # Casquillos PETG deslizantes sobre varilla Ø10
CLR_DOVETAIL = 0.25           # Holgura por cara en colas de milano 60°
CLR_BEARING_FIT = 0.10        # Ajuste rodamiento 623ZZ / LM10UU
MOUNT_HOLE_D = 4.5            # Fijación a tablero base (tornillos madera/M4)

# --- Carro móvil (abierto por detrás para listones largos) ---
CAR_X_START = 290.0
CAR_X_LEN = 110.0             # X = 290..400 mm
CAR_X_CENTER = CAR_X_START + CAR_X_LEN / 2.0  # 345.0 mm
LM10UU_X1 = 308.5             # 294..323 mm
LM10UU_X2 = 381.5             # 367..396 mm
CAR_DECK_Z_BOT = 27.5
CAR_DECK_Z_TOP = 35.0
PILLAR_X_W = 38.0             # X = 326..364 mm
PILLAR_INNER_Y = 36.0         # Corredor totalmente abierto: 72 mm de ancho
PILLAR_OUTER_Y = 50.0         # Pared maciza 14 mm (9 mm tras ranura dovetail)
PILLAR_TOP_Z = 82.0

# Posición nominal mesa Z (listón 15×30 mm centrado en Z_SPINDLE = 72.0 mm)
WOOD_H = 15.0
WOOD_W = 30.0
TABLE_TOP_Z = Z_SPINDLE - WOOD_H / 2.0   # 64.5 mm
TABLE_THK = 12.0                          # Z = 52.5..64.5 mm
TABLE_X_START = 295.0
TABLE_X_END = 398.0                       # 103 mm largo (libre tras pilar 364)
Z_SCREW_X = 345.0
Z_SCREW_Y = -59.5

# Posición nominal tope X (en X = 382 mm, totalmente despejado del pilar Z)
X_DOVE_CENTER = 382.0
X_SCREW_Z = 72.0
FENCE_INNER_Y = WOOD_W / 2.0              # +15.0 mm (apoya listón de 30 mm)
FENCE_THK = 6.0
FENCE_H = 14.0                            # Z = 64.5..78.5 mm (bajo puente prensa)

# Puente guía deslizante (2× 623ZZ apilados)
GUIDE_X_CENTER = 250.0
GUIDE_SLEEVE_L = 20.0                     # X = 240..260 mm
GUIDE_ARCH_THK = 14.0                     # X = 243..257 mm

# Bloque trasero de varillas
REAR_X_START = 432.0
REAR_X_END = 450.0


# ==============================================================================
# 2. FUNCIONES AUXILIARES DE GEOMETRIA
# ==============================================================================

def rounded_rect_face(w: float, h: float, r: float) -> Face:
    """2D centered rounded rectangle on XY plane."""
    r = min(r, w / 2.0 - 0.1, h / 2.0 - 0.1)
    with BuildSketch() as sk:
        RectangleRounded(w, h, r)
    return sk.sketch.faces()[0]


def make_rod_block_lower(x_start: float, x_end: float, half_y: float = 66.0,
                         top_z: float = 32.0, add_mount_holes: bool = True,
                         add_pinch: bool = True) -> Solid:
    """Standard lower rail block sitting flush on Z=0 with twin Ø10 bores,
    outer pinch slits, M3*6*5 vertical clamp bosses, and base mounting holes."""
    x_len = x_end - x_start
    xc = 0.5 * (x_start + x_end)
    with BuildPart() as bp:
        # Base body
        with Locations((xc, 0, top_z / 2.0)):
            Box(x_len, half_y * 2.0, top_z)
        # Step down outer flange outside ±54 mm for clean screw head seating
        for sy in (-1, 1):
            with Locations((xc, sy * (half_y - 6.0), top_z - 10.0)):
                Box(x_len + 0.2, 12.2, 20.2, mode=Mode.SUBTRACT)
        # Twin Ø10.0 mm rod bores
        for sy in (-1, 1):
            with Locations((xc, sy * RAIL_Y, Z_RAIL)):
                Cylinder(radius=RAIL_R, height=x_len + 2.0,
                         rotation=(0, 90, 0), mode=Mode.SUBTRACT)
            if add_pinch:
                # Outer horizontal pinch slit at Z_RAIL from outer edge of bore
                slit_y0 = sy * (RAIL_Y + 4.0)
                slit_y1 = sy * (half_y - 12.0)
                sy_c = 0.5 * (slit_y0 + slit_y1)
                sy_w = abs(slit_y1 - slit_y0) + 2.0
                with Locations((xc, sy_c, Z_RAIL)):
                    Box(x_len + 1.0, sy_w, 2.0, mode=Mode.SUBTRACT)
                # M3 pinch screw clearance (top half) and M3*6*5 pilot (bottom half)
                py = sy * (RAIL_Y + 9.0)
                with Locations((xc, py, top_z - 6.5)):
                    Cylinder(radius=1.7, height=13.5, mode=Mode.SUBTRACT)
                with Locations((xc, py, top_z - 1.5)):
                    Cylinder(radius=3.1, height=3.5, mode=Mode.SUBTRACT)
                with Locations((xc, py, Z_RAIL - 1.0 - M3_6_PILOT_H / 2.0)):
                    Cylinder(radius=M3_6_PILOT_D / 2.0, height=M3_6_PILOT_H,
                             mode=Mode.SUBTRACT)
            if add_mount_holes:
                with Locations((xc, sy * (half_y - 6.0), 6.0)):
                    Cylinder(radius=MOUNT_HOLE_D / 2.0, height=14.0,
                             mode=Mode.SUBTRACT)
                with Locations((xc, sy * (half_y - 6.0), 10.5)):
                    Cylinder(radius=4.2, height=4.0, mode=Mode.SUBTRACT)
    return bp.part


def make_dovetail_profile_2d(base_w: float, depth: float, clearance: float = 0.0) -> Face:
    """Isosceles 60° dovetail trapezoid centered on Y=0 with base at X=0 extending to +depth.
    Wider at X=depth (trapped tongue), narrower neck at X=0."""
    # tan(30°) = 0.57735 -> neck half-width shrinks by depth / tan(60°)
    flare = depth / math.tan(math.radians(60.0))
    hw_wide = base_w / 2.0 - clearance
    hw_neck = max(1.0, hw_wide - flare)
    pts = [
        (0.0, -hw_neck),
        (depth, -hw_wide),
        (depth, hw_wide),
        (0.0, hw_neck),
    ]
    with BuildSketch() as sk:
        with BuildLine():
            Polyline(*pts, close=True)
        make_face()
    return sk.sketch.faces()[0]


def make_dovetail_xz_cut(xc: float, y_start: float, y_end: float, z_top: float,
                         base_w: float = 18.0, depth: float = 5.0,
                         clearance: float = 0.0, trim_bottom: float = 0.0) -> Solid:
    """Explicit 60° dovetail prism plunging along -Z from z_top, running Y=y_start..y_end.
    Use identical base_w and depth for matching male/female walls, plus clearance & trim_bottom."""
    flare = depth / math.tan(math.radians(60.0))
    hw_wide = base_w / 2.0 - clearance
    hw_neck = max(1.0, hw_wide - flare)
    z_bot_full = z_top - depth
    z_bot_trim = z_bot_full + trim_bottom
    # Keep exact 60° slope at z_bot_trim
    hw_bot = hw_wide - trim_bottom / math.tan(math.radians(60.0))
    pts = [
        (xc - hw_neck, z_top),
        (xc - hw_bot, z_bot_trim),
        (xc + hw_bot, z_bot_trim),
        (xc + hw_neck, z_top),
    ]
    with BuildPart(mode=Mode.PRIVATE) as bp:
        with BuildSketch(Plane.XZ.offset(-y_end)) as sk:
            with BuildLine():
                Polyline(*pts, close=True)
            make_face()
        extrude(sk.sketch, amount=y_end - y_start)
    return bp.part


def make_dovetail_z_prism(xc: float, y_face: float, outward_sign: int,
                          z_bot: float, z_top: float,
                          base_w: float = 20.0, depth: float = 5.0,
                          clearance: float = 0.0) -> Solid:
    """Explicit 60° vertical dovetail prism centered at xc, opening at y_face and
    extending in outward_sign (+1 or -1) along Y by depth, from z_bot to z_top."""
    flare = depth / math.tan(math.radians(60.0))
    hw_wide = base_w / 2.0 - clearance
    hw_neck = max(1.0, hw_wide - flare)
    y_deep = y_face + outward_sign * depth
    pts = [
        (xc - hw_neck, y_face),
        (xc - hw_wide, y_deep),
        (xc + hw_wide, y_deep),
        (xc + hw_neck, y_face),
    ]
    with BuildPart(mode=Mode.PRIVATE) as bp:
        with BuildSketch(Plane.XY.offset(z_bot)) as sk:
            with BuildLine():
                Polyline(*pts, close=True)
            make_face()
        extrude(sk.sketch, amount=z_top - z_bot)
    return bp.part


def make_hex_prism(af: float, height: float) -> Solid:
    """Regular hex prism with given across-flats distance and height along Z."""
    circum_r = af / math.sqrt(3.0)
    with BuildPart(mode=Mode.PRIVATE) as bp:
        with BuildSketch() as sk:
            RegularPolygon(radius=circum_r, side_count=6)
        extrude(sk.sketch, amount=height)
    return bp.part


# ==============================================================================
# 3. CONSTRUCCION DE PIEZAS IMPRIMIBLES (PETG)
# ==============================================================================

def build_c1_front_clamp():
    """01_cabezal_delantero_base + 02_cabezal_delantero_tapa (EZ Twist collar)."""
    z_split_lo = Z_SPINDLE - C1_SPLIT_GAP / 2.0   # 70.75
    z_split_hi = Z_SPINDLE + C1_SPLIT_GAP / 2.0   # 73.25
    saddle_hw = 28.0                               # Y = -28..+28 mm
    top_z_cap = Z_SPINDLE + C1_BORE_DIA / 2.0 + 6.6  # 92.0 mm

    base_lower = make_rod_block_lower(
        C1_X_CENTER - C1_BASE_W / 2.0,
        C1_X_CENTER + C1_BASE_W / 2.0,
        half_y=66.0, top_z=32.0
    )

    with BuildPart() as bp_base:
        add(base_lower)
        # Rising saddle tower
        riser_h = z_split_lo - 32.0
        with Locations((C1_X_CENTER, 0, 32.0 + riser_h / 2.0)):
            Box(C1_CLAMP_W, saddle_hw * 2.0, riser_h)
        # Gusset buttresses along X from base deck up to Z=48 mm
        for sx in (-1, 1):
            with Locations((C1_X_CENTER + sx * (C1_CLAMP_W / 2.0 + 2.0), 0, 38.0)):
                Box(4.0, saddle_hw * 2.0 - 8.0, 12.0)
        # Circular EZ Twist bore
        with Locations((C1_X_CENTER, 0, Z_SPINDLE)):
            Cylinder(radius=C1_BORE_DIA / 2.0, height=C1_CLAMP_W + 4.0,
                     rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        # M4*6*6 heat-set insert pilot holes at split face
        for sy in (-1, 1):
            with Locations((C1_X_CENTER, sy * C1_BOLT_Y, z_split_lo - M4_6_PILOT_H / 2.0)):
                Cylinder(radius=M4_6_PILOT_D / 2.0, height=M4_6_PILOT_H + 0.1,
                         mode=Mode.SUBTRACT)
    c1_base = bp_base.part
    c1_base.label = "01_cabezal_delantero_base"
    c1_base.color = Color("#1f2937")

    with BuildPart() as bp_cap:
        cap_h = top_z_cap - z_split_hi
        with Locations((C1_X_CENTER, 0, z_split_hi + cap_h / 2.0)):
            Box(C1_CLAMP_W, saddle_hw * 2.0, cap_h)
        # Upper outer chamfers
        for sy in (-1, 1):
            with Locations((C1_X_CENTER, sy * (saddle_hw - 3.5), top_z_cap - 1.5)):
                Box(C1_CLAMP_W + 0.2, 7.2, 3.2, mode=Mode.SUBTRACT)
        # Circular EZ Twist upper bore
        with Locations((C1_X_CENTER, 0, Z_SPINDLE)):
            Cylinder(radius=C1_BORE_DIA / 2.0, height=C1_CLAMP_W + 4.0,
                     rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        # M4 through holes + counterbores
        for sy in (-1, 1):
            with Locations((C1_X_CENTER, sy * C1_BOLT_Y, z_split_hi + cap_h / 2.0)):
                Cylinder(radius=2.25, height=cap_h + 1.0, mode=Mode.SUBTRACT)
            with Locations((C1_X_CENTER, sy * C1_BOLT_Y, top_z_cap - 2.5)):
                Cylinder(radius=4.1, height=6.0, mode=Mode.SUBTRACT)
    c1_cap = bp_cap.part
    c1_cap.label = "02_cabezal_delantero_tapa"
    c1_cap.color = Color("#2563eb")

    return c1_base, c1_cap


def build_c2_rear_clamp():
    """03_cabezal_trasero_base + 04_cabezal_trasero_cuna_ajustable + 05_cabezal_trasero_tapa.
    Solid Dremel 4250 mid-body clamp with ±2 mm coaxiality calibration saddle."""
    z_d2 = Z_SPINDLE + C2_Z_OFFSET                # 73.4 mm
    z_split_lo = z_d2 - C2_SPLIT_GAP / 2.0        # 72.15 mm
    z_split_hi = z_d2 + C2_SPLIT_GAP / 2.0        # 74.65 mm
    z_deck = 38.0                                 # Base top calibration deck
    saddle_hw = 42.0                              # Y = -42..+42 mm
    top_z_cap = z_d2 + C2_BORE_H / 2.0 + 7.3      # 109.5 mm

    base_lower = make_rod_block_lower(
        C2_X_CENTER - C2_BASE_W / 2.0,
        C2_X_CENTER + C2_BASE_W / 2.0,
        half_y=66.0, top_z=32.0
    )

    with BuildPart() as bp_base:
        add(base_lower)
        # Raised calibration deck (Z=32..38 mm)
        with Locations((C2_X_CENTER, 0, 35.0)):
            Box(C2_CLAMP_W, 82.0, 6.0)
        # 2× M4*6*6 heat-set insert bosses for locking adjustable cradle
        for sy in (-1, 1):
            with Locations((C2_X_CENTER, sy * C2_BOLT_Y, z_deck - M4_6_PILOT_H / 2.0)):
                Cylinder(radius=M4_6_PILOT_D / 2.0, height=M4_6_PILOT_H + 0.1,
                         mode=Mode.SUBTRACT)
    c2_base = bp_base.part
    c2_base.label = "03_cabezal_trasero_base"
    c2_base.color = Color("#1f2937")

    # Helper to make C2 superellipse bore cutter along X axis
    def cut_d2_bore():
        with BuildSketch(Plane.YZ.offset(C2_X_CENTER - C2_CLAMP_W / 2.0 - 2.0)) as sk:
            with Locations((0, z_d2)):
                RectangleRounded(C2_BORE_W, C2_BORE_H, C2_BORE_R)
        extrude(sk.sketch, amount=C2_CLAMP_W + 4.0, mode=Mode.SUBTRACT)

    # 04 Adjustable lower cradle (sits directly on Z=38.0 mm)
    with BuildPart() as bp_cradle:
        h_cradle = z_split_lo - z_deck
        with Locations((C2_X_CENTER, 0, z_deck + h_cradle / 2.0)):
            Box(C2_CLAMP_W, saddle_hw * 2.0, h_cradle)
        cut_d2_bore()
        # Side calibration access cutouts leaving 4.3 mm solid wall around Dremel bore (25.2 mm -> cutout starts at 29.5 mm)
        # and 2.65 mm solid floor beneath top M4*6*6 insert (64.65 mm -> cutout top at 62.0 mm)
        for sy in (-1, 1):
            with Locations((C2_X_CENTER, sy * 37.5, 53.0)):
                Box(C2_CLAMP_W + 1.0, 16.0, 18.0, mode=Mode.SUBTRACT)
            # Bottom flange slotted hole (4.4 × 8.4 mm along Y for ±2 mm lateral trim)
            with BuildSketch(Plane.XY.offset(z_deck - 0.5)) as sk_slot:
                with Locations((C2_X_CENTER, sy * C2_BOLT_Y)):
                    SlotOverall(8.4, 4.4, rotation=90)
            extrude(sk_slot.sketch, amount=7.5, mode=Mode.SUBTRACT)
            # M4*6*6 heat-set insert pilot hole for top cap bolts
            with Locations((C2_X_CENTER, sy * C2_BOLT_Y, z_split_lo - M4_6_PILOT_H / 2.0)):
                Cylinder(radius=M4_6_PILOT_D / 2.0, height=M4_6_PILOT_H + 0.1,
                         mode=Mode.SUBTRACT)
    c2_cradle = bp_cradle.part
    c2_cradle.label = "04_cabezal_trasero_cuna_ajustable"
    c2_cradle.color = Color("#374151")

    # 05 Top split cap
    with BuildPart() as bp_cap:
        cap_h = top_z_cap - z_split_hi
        with Locations((C2_X_CENTER, 0, z_split_hi + cap_h / 2.0)):
            Box(C2_CLAMP_W, saddle_hw * 2.0, cap_h)
        cut_d2_bore()
        for sy in (-1, 1):
            # Side weight-relief step
            with Locations((C2_X_CENTER, sy * (saddle_hw - 3.0), top_z_cap - 4.0)):
                Box(C2_CLAMP_W + 0.2, 6.2, 8.2, mode=Mode.SUBTRACT)
            # Through clearance hole + counterbore
            with Locations((C2_X_CENTER, sy * C2_BOLT_Y, z_split_hi + cap_h / 2.0)):
                Cylinder(radius=2.25, height=cap_h + 1.0, mode=Mode.SUBTRACT)
            with Locations((C2_X_CENTER, sy * C2_BOLT_Y, top_z_cap - 4.0)):
                Cylinder(radius=4.1, height=9.0, mode=Mode.SUBTRACT)
    c2_cap = bp_cap.part
    c2_cap.label = "05_cabezal_trasero_tapa"
    c2_cap.color = Color("#2563eb")

    return c2_base, c2_cradle, c2_cap


def build_rear_rod_block():
    """06_bloque_trasero_varillas (X = 432..450 mm)."""
    blk = make_rod_block_lower(REAR_X_START, REAR_X_END, half_y=66.0, top_z=34.0)
    with BuildPart() as bp:
        add(blk)
        # Central relief pocket so block is light and flat (wood bar glides way above at Z=64.5)
        with Locations(((REAR_X_START + REAR_X_END) / 2.0, 0, 26.0)):
            Box(REAR_X_END - REAR_X_START + 1.0, 50.0, 18.0, mode=Mode.SUBTRACT)
    rear = bp.part
    rear.label = "06_bloque_trasero_varillas"
    rear.color = Color("#1f2937")
    return rear


def build_depth_stop():
    """07_tope_profundidad (split collar on Y=+40 rod at X=158..170 mm)."""
    xc = 164.0
    width = 12.0
    with BuildPart() as bp:
        with Locations((xc, RAIL_Y, Z_RAIL)):
            Cylinder(radius=12.5, height=width, rotation=(0, 90, 0))
        # Clamp tab extending in +Y
        with Locations((xc, RAIL_Y + 12.0, Z_RAIL)):
            Box(width, 16.0, 16.0)
        # Trim flat bottom at Z=5.5 mm for clearance above base
        with Locations((xc, RAIL_Y + 5.0, 2.5)):
            Box(width + 2.0, 45.0, 6.0, mode=Mode.SUBTRACT)
        # Ø10.0 mm rod bore
        with Locations((xc, RAIL_Y, Z_RAIL)):
            Cylinder(radius=RAIL_R, height=width + 2.0, rotation=(0, 90, 0),
                     mode=Mode.SUBTRACT)
        # Horizontal pinch slit
        with Locations((xc, RAIL_Y + 12.5, Z_RAIL)):
            Box(width + 2.0, 17.0, 2.0, mode=Mode.SUBTRACT)
        # M3 bolt clearance + M3*6*5 insert pilot
        with Locations((xc, RAIL_Y + 14.0, Z_RAIL + 4.5)):
            Cylinder(radius=1.7, height=10.0, mode=Mode.SUBTRACT)
        with Locations((xc, RAIL_Y + 14.0, Z_RAIL - 1.0 - M3_6_PILOT_H / 2.0)):
            Cylinder(radius=M3_6_PILOT_D / 2.0, height=M3_6_PILOT_H, mode=Mode.SUBTRACT)
    stop = bp.part
    stop.label = "07_tope_profundidad"
    stop.color = Color("#dc2626")
    return stop


def build_guide_bridge():
    """08_puente_guia_broca + 09_puente_guia_tapa_623zz (2× stacked 623ZZ bearings).
    Rests by gravity on top of the Ø10 mm rails (sleeve center at Z = Z_RAIL - 0.15 mm
    so bore top touches steel rod cleanly at Z = Z_RAIL + 5.0 mm = 23.0 mm)."""
    z_sleeve = Z_RAIL - CLR_SLIP_RADIAL            # 17.85 mm (exact top tangency)
    sleeve_r_in = RAIL_R + CLR_SLIP_RADIAL         # 5.15 mm (Ø10.30 mm PETG slip bore)
    sleeve_r_out = 10.0
    bearing_pocket_r = (B623ZZ_OD + CLR_BEARING_FIT) / 2.0  # 5.05 mm (Ø10.10 mm)
    cap_x0 = GUIDE_X_CENTER + 4.0                  # 254.0 mm
    cap_thk = 4.0                                  # X = 254..258 mm

    with BuildPart() as bp_body:
        # Twin sliding sleeves
        for sy in (-1, 1):
            with Locations((GUIDE_X_CENTER, sy * RAIL_Y, z_sleeve)):
                Cylinder(radius=sleeve_r_out, height=GUIDE_SLEEVE_L,
                         rotation=(0, 90, 0))
        # Cross beam uniting sleeves
        with Locations((GUIDE_X_CENTER, 0, 21.5)):
            Box(GUIDE_ARCH_THK, RAIL_Y * 2.0, 12.0)
        # Vertical bridge tower rising to spindle bearing boss
        with Locations((GUIDE_X_CENTER, 0, 49.0)):
            Box(GUIDE_ARCH_THK, 38.0, 50.0)
        # Triangular/stepped side ribs for stiffness (clean chamfered A-frame)
        with BuildSketch(Plane.YZ.offset(GUIDE_X_CENTER - GUIDE_ARCH_THK / 2.0)) as sk_ribs:
            Polygon(
                (-RAIL_Y + 6.0, 26.0),
                (-19.0, 26.0),
                (-19.0, 62.0),
                align=None,
            )
            Polygon(
                (RAIL_Y - 6.0, 26.0),
                (19.0, 26.0),
                (19.0, 62.0),
                align=None,
            )
        extrude(sk_ribs.sketch, amount=GUIDE_ARCH_THK)
        # Upper round bearing boss around 623ZZ (Z=72 mm)
        with Locations((GUIDE_X_CENTER - 1.5, 0, Z_SPINDLE)):
            Cylinder(radius=16.0, height=11.0, rotation=(0, 90, 0))
        # Side ear bosses for cap retainer M3*6*5 inserts at Y = ±12.5 mm
        for sy in (-1, 1):
            with Locations((GUIDE_X_CENTER - 1.5, sy * 12.5, Z_SPINDLE)):
                Cylinder(radius=5.5, height=11.0, rotation=(0, 90, 0))
        # Subtract sliding rail slip bores (Ø10.30 mm)
        for sy in (-1, 1):
            with Locations((GUIDE_X_CENTER, sy * RAIL_Y, z_sleeve)):
                Cylinder(radius=sleeve_r_in, height=GUIDE_SLEEVE_L + 4.0,
                         rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        # Subtract 623ZZ bearing pocket from +X side (X = 246..254 mm)
        with Locations((GUIDE_X_CENTER, 0, Z_SPINDLE)):
            Cylinder(radius=bearing_pocket_r, height=2.0 * B623ZZ_W,
                     rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        # Through drill clearance bore on -X shoulder (Ø6.5 mm leaves 1.75 mm outer-race lip)
        with Locations((GUIDE_X_CENTER - 5.0, 0, Z_SPINDLE)):
            Cylinder(radius=3.25, height=10.0, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        # Trim +X face flush at cap_x0 = 254.0 mm
        with Locations((cap_x0 + 5.0, 0, Z_SPINDLE)):
            Box(10.0, 50.0, 40.0, mode=Mode.SUBTRACT)
        # 2× M3*6*5 heat-set insert pilots at +X face (Y = ±12.5 mm)
        for sy in (-1, 1):
            with Locations((cap_x0 - M3_6_PILOT_H / 2.0, sy * 12.5, Z_SPINDLE)):
                Cylinder(radius=M3_6_PILOT_D / 2.0, height=M3_6_PILOT_H + 0.1,
                         rotation=(0, 90, 0), mode=Mode.SUBTRACT)
    body = bp_body.part
    body.label = "08_puente_guia_broca"
    body.color = Color("#0284c7")

    with BuildPart() as bp_cap:
        with Locations((cap_x0 + cap_thk / 2.0, 0, Z_SPINDLE)):
            Box(cap_thk, 36.0, 14.0)
        # Center clearance boss
        with Locations((cap_x0 + cap_thk / 2.0, 0, Z_SPINDLE)):
            Cylinder(radius=9.5, height=cap_thk, rotation=(0, 90, 0))
        # Through bore Ø6.5 mm (clamps outer race of 623ZZ, leaves drill & inner race free)
        with Locations((cap_x0 + cap_thk / 2.0, 0, Z_SPINDLE)):
            Cylinder(radius=3.25, height=cap_thk + 2.0, rotation=(0, 90, 0),
                     mode=Mode.SUBTRACT)
        # 2× M3 clearance holes
        for sy in (-1, 1):
            with Locations((cap_x0 + cap_thk / 2.0, sy * 12.5, Z_SPINDLE)):
                Cylinder(radius=1.7, height=cap_thk + 2.0, rotation=(0, 90, 0),
                         mode=Mode.SUBTRACT)
    cap = bp_cap.part
    cap.label = "09_puente_guia_tapa_623zz"
    cap.color = Color("#38bdf8")

    return body, cap


def build_carriage_base():
    """10_carro_base_lm10uu: twin LM10UU cradles per rod + open-backed twin Z pillars
    with vertical 60° female dovetail ways + Z-leadscrew support arms at Y=-58 mm."""
    z_bot_housing = 4.5
    with BuildPart() as bp:
        # 4× LM10UU bearing blocks (2 per rod)
        for sy in (-1, 1):
            for bx in (LM10UU_X1, LM10UU_X2):
                with Locations((bx, sy * RAIL_Y, 16.0)):
                    Box(LM10UU_L + 8.0, 29.0, 23.0)
            # Side stiffening wall connecting the two housings
            with Locations((CAR_X_CENTER, sy * RAIL_Y, 19.0)):
                Box(CAR_X_LEN, 24.0, 17.0)
        # Horizontal bridge deck uniting left & right sides (Z = 27.5..35.0 mm)
        with Locations((CAR_X_CENTER, 0, 0.5 * (CAR_DECK_Z_BOT + CAR_DECK_Z_TOP))):
            Box(CAR_X_LEN, 102.0, CAR_DECK_Z_TOP - CAR_DECK_Z_BOT)
        # Twin vertical Z-pillars outside wood corridor (Y = ±36..±50 mm, X = 326..364 mm)
        pillar_h = PILLAR_TOP_Z - CAR_DECK_Z_TOP
        for sy in (-1, 1):
            with Locations((CAR_X_CENTER, sy * 0.5 * (PILLAR_INNER_Y + PILLAR_OUTER_Y),
                            CAR_DECK_Z_TOP + pillar_h / 2.0)):
                Box(PILLAR_X_W, PILLAR_OUTER_Y - PILLAR_INNER_Y, pillar_h)
            # Base longitudinal gussets reinforcing pillars (top at Z=49 mm -> clears Z-table arm at 53.5 mm!)
            for sx in (-1, 1):
                with Locations((CAR_X_CENTER + sx * (PILLAR_X_W / 2.0 + 7.0),
                                sy * 0.5 * (PILLAR_INNER_Y + PILLAR_OUTER_Y),
                                CAR_DECK_Z_TOP + 7.0)):
                    Box(14.0, PILLAR_OUTER_Y - PILLAR_INNER_Y, 14.0)
        # Lower & upper Z-leadscrew support arms on -Y pillar (X=345, Y=-59.5)
        with Locations((Z_SCREW_X, Z_SCREW_Y, 32.5)):
            Box(24.0, 22.0, 10.0)
        with Locations((Z_SCREW_X, Z_SCREW_Y, PILLAR_TOP_Z + 2.5)):
            Box(24.0, 22.0, 7.0)
        # Subtract LM10UU bearing pockets (OD 19.1 mm, L 29.1 mm) and through Ø12 mm rod bores
        for sy in (-1, 1):
            with Locations((CAR_X_CENTER, sy * RAIL_Y, Z_RAIL)):
                Cylinder(radius=RAIL_R + 1.0, height=CAR_X_LEN + 6.0,
                         rotation=(0, 90, 0), mode=Mode.SUBTRACT)
            for bx in (LM10UU_X1, LM10UU_X2):
                with Locations((bx, sy * RAIL_Y, Z_RAIL)):
                    Cylinder(radius=(LM10UU_OD + CLR_BEARING_FIT) / 2.0,
                             height=LM10UU_L + 0.2,
                             rotation=(0, 90, 0), mode=Mode.SUBTRACT)
                # Bottom pinch slit & M3*6*5 clamp hole on outer side
                with Locations((bx, sy * (RAIL_Y + 9.5), Z_RAIL)):
                    Box(LM10UU_L - 4.0, 11.0, 2.0, mode=Mode.SUBTRACT)
                with Locations((bx, sy * (RAIL_Y + 11.0), Z_RAIL + 7.5)):
                    Cylinder(radius=1.7, height=14.0, mode=Mode.SUBTRACT)
                with Locations((bx, sy * (RAIL_Y + 11.0), Z_RAIL - 1.0 - M3_6_PILOT_H / 2.0)):
                    Cylinder(radius=M3_6_PILOT_D / 2.0, height=M3_6_PILOT_H,
                             mode=Mode.SUBTRACT)
        # Subtract vertical 60° female dovetail grooves on inner faces of twin pillars
        for sy in (-1, 1):
            dt_cut = make_dovetail_z_prism(
                xc=CAR_X_CENTER,
                y_face=sy * PILLAR_INNER_Y,
                outward_sign=sy,
                z_bot=CAR_DECK_Z_TOP - 1.0,
                z_top=PILLAR_TOP_Z + 2.0,
                base_w=20.0,
                depth=5.0,
                clearance=0.0,
            )
            insert(dt_cut, mode=Mode.SUBTRACT)
        # Z-dovetail lock M4*4*6 insert hole on +Y pillar outside face
        with Locations((CAR_X_CENTER, PILLAR_OUTER_Y - M4_4_PILOT_H / 2.0, 58.0)):
            Cylinder(radius=M4_4_PILOT_D / 2.0, height=M4_4_PILOT_H + 0.2,
                     rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        # Z-leadscrew clearance bores (Ø6.4 mm) + lower thrust bearing hex nut recess
        with Locations((Z_SCREW_X, Z_SCREW_Y, 32.5)):
            Cylinder(radius=M6_CLEAR_D / 2.0, height=14.0, mode=Mode.SUBTRACT)
        with Locations((Z_SCREW_X, Z_SCREW_Y, PILLAR_TOP_Z + 2.5)):
            Cylinder(radius=M6_CLEAR_D / 2.0, height=12.0, mode=Mode.SUBTRACT)
    base = bp.part
    base.label = "10_carro_base_lm10uu"
    base.color = Color("#1e293b")
    return base


def build_z_elevator_table():
    """11_carro_mesa_elevadora_z: Z-elevator riding in twin 60° pillar dovetails,
    horizontal X-dovetail slot at X=382 mm, M6 Z-nut arm at Y=-58, M6 X-thrust mount
    at +Y, and 2× M4*6*6 hold-down clamp bridge posts at (X=312, Y=±29)."""
    z_bot = TABLE_TOP_Z - TABLE_THK               # 52.5 mm
    xc_t = 0.5 * (TABLE_X_START + TABLE_X_END)    # 346.5 mm
    len_t = TABLE_X_END - TABLE_X_START           # 103.0 mm
    table_hw = PILLAR_INNER_Y - 0.3               # 35.7 mm (0.3 mm slide clearance)

    with BuildPart() as bp:
        # Main flat table slab
        with Locations((xc_t, 0, z_bot + TABLE_THK / 2.0)):
            Box(len_t, table_hw * 2.0, TABLE_THK)
        # Twin vertical 60° male dovetail runners engaging pillar grooves (flush on z_bot for support-free flat printing!)
        for sy in (-1, 1):
            dt_runner = make_dovetail_z_prism(
                xc=CAR_X_CENTER,
                y_face=sy * PILLAR_INNER_Y,
                outward_sign=sy,
                z_bot=z_bot,
                z_top=z_bot + TABLE_THK,
                base_w=20.0,
                depth=4.6,
                clearance=CLR_DOVETAIL,
            )
            insert(dt_runner)
            # Short connecting tab between table edge (35.7) and dovetail neck (36.0)
            # Width 12.6 mm (< 13.7 mm dovetail neck) so zero overlap with pillar groove lips!
            with Locations((CAR_X_CENTER, sy * (table_hw + 0.15), z_bot + TABLE_THK / 2.0)):
                Box(12.6, 0.35, TABLE_THK)
        # Z-axis elevator nut arm wrapping around -Y pillar flush on z_bot (Z=52.5..62.5 mm) to reach Y=-59.5
        # Width 16 mm -> Y=-67.5..-51.5 (1.5 mm clear outside -Y pillar at Y=-50!)
        with Locations((CAR_X_CENTER, Z_SCREW_Y, z_bot + 5.0)):
            Box(22.0, 16.0, 10.0)
        # Connecting side cheek below pillar front edge (X=318..325 -> clears pillar at X=326!)
        with Locations((321.5, -49.0, z_bot + 5.0)):
            Box(7.0, 28.0, 10.0)
        # Rearward arm stays at Y=-63.0..-53.0 -> 3.0 mm clear outside -Y pillar (Y=-50)!
        with Locations((333.5, -58.0, z_bot + 5.0)):
            Box(29.0, 10.0, 10.0)
        # X-axis leadscrew thrust block on +Y rear edge of table (X=382, Y=+35..+44)
        with Locations((X_DOVE_CENTER, 39.5, TABLE_TOP_Z + 7.5)):
            Box(22.0, 9.0, 19.0)
        # Subtract horizontal X-axis 60° female dovetail groove running along Y across table top
        dt_x_cut = make_dovetail_xz_cut(
            xc=X_DOVE_CENTER,
            y_start=-table_hw - 2.0,
            y_end=table_hw + 2.0,
            z_top=TABLE_TOP_Z,
            base_w=18.0,
            depth=5.0,
            clearance=0.0,
        )
        insert(dt_x_cut, mode=Mode.SUBTRACT)
        # Z-leadscrew bore + captive M6 hex nut pocket on Z-nut arm
        with Locations((Z_SCREW_X, Z_SCREW_Y, z_bot + 5.0)):
            Cylinder(radius=M6_CLEAR_D / 2.0, height=14.0, mode=Mode.SUBTRACT)
        nut_z = make_hex_prism(M6_NUT_AF, M6_NUT_H).translate((Z_SCREW_X, Z_SCREW_Y, z_bot))
        add(nut_z, mode=Mode.SUBTRACT)
        # X-leadscrew bore at (X=382, Z=72.0 mm) through thrust block
        with Locations((X_DOVE_CENTER, 39.5, X_SCREW_Z)):
            Cylinder(radius=M6_CLEAR_D / 2.0, height=14.0, rotation=(90, 0, 0),
                     mode=Mode.SUBTRACT)
        # X-dovetail lock M4*4*6 insert hole on +X rear face of table
        with Locations((TABLE_X_END - M4_4_PILOT_H / 2.0, -18.0, TABLE_TOP_Z - 3.5)):
            Cylinder(radius=M4_4_PILOT_D / 2.0, height=M4_4_PILOT_H + 0.2,
                     rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        # 2× M4*6*6 heat-set insert pilot holes for top hold-down clamp bridge (X=312, Y=±29)
        for sy in (-1, 1):
            with Locations((312.0, sy * 29.0, TABLE_TOP_Z - M4_6_PILOT_H / 2.0)):
                Cylinder(radius=M4_6_PILOT_D / 2.0, height=M4_6_PILOT_H + 0.1,
                         mode=Mode.SUBTRACT)
        # 2× Ø4.2 mm V-block locating pin holes (X=332, Y=±22)
        for sy in (-1, 1):
            with Locations((332.0, sy * 22.0, TABLE_TOP_Z - 2.5)):
                Cylinder(radius=2.1, height=5.2, mode=Mode.SUBTRACT)
    tbl = bp.part
    tbl.label = "11_carro_mesa_elevadora_z"
    tbl.color = Color("#0f766e")
    return tbl


def build_x_fence():
    """12_carro_tope_lateral_x: 100 mm long L-fence riding in table's X-dovetail
    driven by the M6 X-leadscrew (captive M6 hex nut pocket on fence boss)."""
    xc_f = 0.5 * (TABLE_X_START + TABLE_X_END)    # 346.5 mm
    len_f = TABLE_X_END - TABLE_X_START - 3.0     # 100.0 mm
    with BuildPart() as bp:
        # Main vertical fence blade flush against +Y edge of 15×30 wood strip
        with Locations((xc_f, FENCE_INNER_Y + FENCE_THK / 2.0,
                        TABLE_TOP_Z + FENCE_H / 2.0)):
            Box(len_f, FENCE_THK, FENCE_H)
        # Thickened M6 nut boss aligned with X_DOVE_CENTER = 382 mm, Z = 72 mm
        with Locations((X_DOVE_CENTER, FENCE_INNER_Y + FENCE_THK + 4.5, X_SCREW_Z)):
            Box(20.0, 9.0, 14.0)
        # Male 60° dovetail slider tongue matching table groove exactly (0.25 mm/side, 0.4 mm bottom gap)
        dt_x_tongue = make_dovetail_xz_cut(
            xc=X_DOVE_CENTER,
            y_start=FENCE_INNER_Y,
            y_end=FENCE_INNER_Y + FENCE_THK + 9.0,
            z_top=TABLE_TOP_Z,
            base_w=18.0,
            depth=5.0,
            clearance=CLR_DOVETAIL,
            trim_bottom=0.4,
        )
        insert(dt_x_tongue)
        # M6 clearance bore + captive M6 hex nut pocket inside fence boss
        with Locations((X_DOVE_CENTER, FENCE_INNER_Y + FENCE_THK + 4.5, X_SCREW_Z)):
            Cylinder(radius=M6_CLEAR_D / 2.0, height=16.0, rotation=(90, 0, 0),
                     mode=Mode.SUBTRACT)
        nut_x = make_hex_prism(M6_NUT_AF, M6_NUT_H).rotate(Axis.X, 90.0).translate(
            (X_DOVE_CENTER, FENCE_INNER_Y + FENCE_THK + 7.5, X_SCREW_Z)
        )
        add(nut_x, mode=Mode.SUBTRACT)
    fence = bp.part
    fence.label = "12_carro_tope_lateral_x"
    fence.color = Color("#ea580c")
    return fence


def build_clamp_bridge():
    """13_carro_puente_prensa: Top hold-down clamp bridge spanning Y=-35..+35 mm
    resting on top of the 15×30 mm plywood strip (Z = 79.5 mm)."""
    z_clamp_bot = TABLE_TOP_Z + WOOD_H            # 79.5 mm
    with BuildPart() as bp:
        with Locations((312.0, 0, z_clamp_bot + 4.5)):
            Box(16.0, 70.0, 9.0)
        # Pressure rib pressing squarely over the wood corridor Y=-18..+18
        with Locations((312.0, 0, z_clamp_bot + 10.5)):
            Box(10.0, 42.0, 3.0)
        # Side M4 clamp slots at Y=±29 mm
        for sy in (-1, 1):
            with Locations((312.0, sy * 29.0, z_clamp_bot + 4.5)):
                Cylinder(radius=2.25, height=12.0, mode=Mode.SUBTRACT)
            with Locations((312.0, sy * 29.0, z_clamp_bot + 8.0)):
                Cylinder(radius=4.1, height=4.0, mode=Mode.SUBTRACT)
    clamp = bp.part
    clamp.label = "13_carro_puente_prensa"
    clamp.color = Color("#eab308")
    return clamp


def build_handwheel(name: str) -> Solid:
    """15_volante_m6_graduado: Ø26 mm × 12 mm graduated M6 handwheel (10 ticks = 0.1 mm)."""
    r_out = 13.0
    h = 12.0
    with BuildPart() as bp:
        Cylinder(radius=r_out, height=h, align=(Align.CENTER, Align.CENTER, Align.MIN))
        # 10 radial tick notches around top perimeter (each 36° = 0.1 mm travel)
        for k in range(10):
            ang = math.radians(k * 36.0)
            tx = (r_out - 0.8) * math.cos(ang)
            ty = (r_out - 0.8) * math.sin(ang)
            with Locations((tx, ty, h - 1.2)):
                Box(2.2, 0.8, 3.0, rotation=(0, 0, k * 36.0), mode=Mode.SUBTRACT)
        # M6 center bore
        Cylinder(radius=M6_CLEAR_D / 2.0, height=h + 2.0,
                 align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        # Captive M6 hex nut pocket on top face
        nut = make_hex_prism(M6_NUT_AF, M6_NUT_H).translate((0, 0, h - M6_NUT_H + 0.1))
        add(nut, mode=Mode.SUBTRACT)
    hw = bp.part
    hw.label = name
    hw.color = Color("#dc2626")
    return hw


def build_vblock_accessory() -> Solid:
    """14_suplemento_bloque_v90: Removable 90° V-block cradle for round bars."""
    with BuildPart() as bp:
        with Locations((0, 0, 10.0)):
            Box(50.0, 48.0, 20.0)
        # 90° V-notch along X
        with BuildSketch(Plane.YZ.offset(-27.0)) as sk_v:
            Polygon((-18.0, 21.0), (18.0, 21.0), (0.0, 3.0), align=None)
        extrude(sk_v.sketch, amount=54.0, mode=Mode.SUBTRACT)
        # 2× bottom locating lugs matching table holes (Y=±22 mm)
        for sy in (-1, 1):
            with Locations((0, sy * 22.0, -1.0)):
                Cylinder(radius=1.9, height=2.2)
    vb = bp.part
    vb.label = "14_suplemento_bloque_v90"
    vb.color = Color("#7c3aed")
    return vb


def build_tolerance_coupon() -> Solid:
    """16_prueba_tolerancias_10min: Fast 55×35×12 mm PETG fit-check coupon."""
    with BuildPart() as bp:
        with Locations((0, 0, 6.0)):
            Box(55.0, 35.0, 12.0)
        # Ø10.30 mm slip bore (for 10 mm steel rod / guide bridge check)
        with Locations((-15.0, 5.0, 6.0)):
            Cylinder(radius=RAIL_R + CLR_SLIP_RADIAL, height=14.0, mode=Mode.SUBTRACT)
        # M4*6*6 heat-set insert pilot hole
        with Locations((2.0, 7.0, 12.0 - M4_6_PILOT_H / 2.0)):
            Cylinder(radius=M4_6_PILOT_D / 2.0, height=M4_6_PILOT_H + 0.2, mode=Mode.SUBTRACT)
        # M3*6*5 heat-set insert pilot hole
        with Locations((14.0, 7.0, 12.0 - M3_6_PILOT_H / 2.0)):
            Cylinder(radius=M3_6_PILOT_D / 2.0, height=M3_6_PILOT_H + 0.2, mode=Mode.SUBTRACT)
        # M6 hex nut pocket
        nut = make_hex_prism(M6_NUT_AF, M6_NUT_H).translate((14.0, -8.0, 12.0 - M6_NUT_H + 0.1))
        add(nut, mode=Mode.SUBTRACT)
        # 60° dovetail female test notch on front (-Y) edge
        dt_c = make_dovetail_z_prism(
            xc=-10.0,
            y_face=-17.5,
            outward_sign=1,
            z_bot=-1.0,
            z_top=13.0,
            base_w=18.0,
            depth=5.0,
            clearance=0.0,
        )
        insert(dt_c, mode=Mode.SUBTRACT)
    coupon = bp.part
    coupon.label = "16_prueba_tolerancias_10min"
    coupon.color = Color("#10b981")
    return coupon


# ==============================================================================
# 4. HERRAJES Y REFERENCIAS (SOLO PARA ENSAMBLAJE Y VERIFICACION 3D)
# ==============================================================================

def build_reference_hardware():
    hw = []
    # 2× Varillas calibradas Ø10 × 450 mm
    for idx, sy in enumerate((-1, 1), start=1):
        with BuildPart() as bp:
            with Locations((RAIL_LENGTH / 2.0, sy * RAIL_Y, Z_RAIL)):
                Cylinder(radius=RAIL_R, height=RAIL_LENGTH, rotation=(0, 90, 0))
        s = bp.part
        s.label = f"hw_varilla_10mm_{idx}"
        s.color = Color("#cbd5e1")
        hw.append(s)

    # 4× LM10UU (10×19×29 mm)
    k = 1
    for sy in (-1, 1):
        for bx in (LM10UU_X1, LM10UU_X2):
            with BuildPart() as bp:
                with Locations((bx, sy * RAIL_Y, Z_RAIL)):
                    Cylinder(radius=LM10UU_OD / 2.0, height=LM10UU_L, rotation=(0, 90, 0))
                    Cylinder(radius=LM10UU_ID / 2.0, height=LM10UU_L + 1.0,
                             rotation=(0, 90, 0), mode=Mode.SUBTRACT)
            s = bp.part
            s.label = f"hw_lm10uu_{k}"
            s.color = Color("#64748b")
            hw.append(s)
            k += 1

    # 2× 623ZZ apilados (3×10×4 mm)
    for idx, bx in enumerate((GUIDE_X_CENTER - 2.0, GUIDE_X_CENTER + 2.0), start=1):
        with BuildPart() as bp:
            with Locations((bx, 0, Z_SPINDLE)):
                Cylinder(radius=B623ZZ_OD / 2.0, height=B623ZZ_W, rotation=(0, 90, 0))
                Cylinder(radius=B623ZZ_ID / 2.0, height=B623ZZ_W + 1.0,
                         rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        s = bp.part
        s.label = f"hw_623zz_{idx}"
        s.color = Color("#94a3b8")
        hw.append(s)

    # Husillo roscado M6 Z (vertical en X=345, Y=-58)
    with BuildPart() as bp:
        with Locations((Z_SCREW_X, Z_SCREW_Y, 66.0)):
            Cylinder(radius=3.0, height=70.0)
    hz = bp.part
    hz.label = "hw_husillo_m6_z"
    hz.color = Color("#9ca3af")
    hw.append(hz)

    # Husillo roscado M6 X (horizontal en X=382, Z=72)
    with BuildPart() as bp:
        with Locations((X_DOVE_CENTER, 43.0, X_SCREW_Z)):
            Cylinder(radius=3.0, height=42.0, rotation=(90, 0, 0))
    hx = bp.part
    hx.label = "hw_husillo_m6_x"
    hx.color = Color("#9ca3af")
    hw.append(hx)

    # Broca referencia DIN 1869 Ø3 mm (X=152..285 mm pasando por los 623ZZ)
    with BuildPart() as bp:
        with Locations((218.5, 0, Z_SPINDLE)):
            Cylinder(radius=1.5, height=133.0, rotation=(0, 90, 0))
    bit = bp.part
    bit.label = "ref_broca_din1869_3mm"
    bit.color = Color("#475569")
    hw.append(bit)

    # Listón contrachapado real 15×30 mm sujeto en el carro (X=285..445 mm)
    with BuildPart() as bp:
        with Locations((365.0, 0, TABLE_TOP_Z + WOOD_H / 2.0)):
            Box(160.0, WOOD_W, WOOD_H)
    wood = bp.part
    wood.label = "ref_liston_15x30"
    wood.color = Color("#d9a066")
    hw.append(wood)

    # Tornillos SHCS M4 simbólicos (cabeza apoyada en el avellanado + vástago tangente al inserto)
    def add_bolt(label, pos, head_z, shaft_len):
        with BuildPart() as bp:
            with Locations((pos[0], pos[1], pos[2])):
                Cylinder(radius=1.9, height=shaft_len)
            with Locations((pos[0], pos[1], head_z + 2.0)):
                Cylinder(radius=3.5, height=4.0)
        b = bp.part
        b.label = label
        b.color = Color("#334155")
        hw.append(b)

    for idx, sy in enumerate((-1, 1), start=1):
        # C1 cap: counterbore floor at 92.0 - 5.5 = 86.5
        add_bolt(f"hw_m4_c1_{idx}", (C1_X_CENTER, sy * C1_BOLT_Y, 76.5), 86.5, 20.0)
        # C2 cap: counterbore floor at 109.5 - 8.5 = 101.0
        add_bolt(f"hw_m4_c2_cap_{idx}", (C2_X_CENTER, sy * C2_BOLT_Y, 84.0), 101.0, 34.0)
        # C2 calibration flange: sits at Z=44.0 (top of bottom flange)
        add_bolt(f"hw_m4_c2_cal_{idx}", (C2_X_CENTER, sy * C2_BOLT_Y, 39.0), 44.0, 10.0)
        # Top hold-down clamp bridge: counterbore floor at 79.5 + 6.0 = 85.5
        add_bolt(f"hw_m4_prensa_{idx}", (312.0, sy * 29.0, 74.5), 85.5, 22.0)

    return hw


# ==============================================================================
# 5. ENSAMBLAJE Y EXPORTACION
# ==============================================================================

c1_base, c1_cap = build_c1_front_clamp()
c2_base, c2_cradle, c2_cap = build_c2_rear_clamp()
rear_block = build_rear_rod_block()
depth_stop = build_depth_stop()
guide_body, guide_cap = build_guide_bridge()
carriage_base = build_carriage_base()
z_table = build_z_elevator_table()
x_fence = build_x_fence()
clamp_bridge = build_clamp_bridge()

hw_z_wheel = build_handwheel("15a_volante_m6_z").translate((Z_SCREW_X, Z_SCREW_Y, 88.0))
hw_x_wheel = build_handwheel("15b_volante_m6_x").rotate(Axis.X, -90.0).translate(
    (X_DOVE_CENTER, 44.0, X_SCREW_Z)
)

vblock_acc = build_vblock_accessory()
tol_coupon = build_tolerance_coupon()

printable_parts = [
    c1_base, c1_cap,
    c2_base, c2_cradle, c2_cap,
    rear_block,
    depth_stop,
    guide_body, guide_cap,
    carriage_base,
    z_table,
    x_fence,
    clamp_bridge,
    hw_z_wheel,
    hw_x_wheel,
]

reference_hw = build_reference_hardware()

# Export individual Bambu Lab A1 print-ready STLs when running directly or enabled
stl_dir = Path(__file__).resolve().parent.parent / "exports" / "stl_bambu_a1"
if os.environ.get("GEMCAD_EXPORT_STLS", "1") == "1":
    stl_dir.mkdir(parents=True, exist_ok=True)
    # Print orientations (rotate to sit flat on bed Z=0 for minimal/zero supports)
    print_specs = [
        ("01_cabezal_delantero_base", c1_base, (0, 0, 0)),
        ("02_cabezal_delantero_tapa", c1_cap, (180, 0, 0)),
        ("03_cabezal_trasero_base", c2_base, (0, 0, 0)),
        ("04_cabezal_trasero_cuna_ajustable", c2_cradle, (0, 0, 0)),
        ("05_cabezal_trasero_tapa", c2_cap, (180, 0, 0)),
        ("06_bloque_trasero_varillas", rear_block, (0, 0, 0)),
        ("07_tope_profundidad", depth_stop, (0, 90, 0)),
        ("08_puente_guia_broca", guide_body, (0, 90, 0)),
        ("09_puente_guia_tapa_623zz", guide_cap, (0, 90, 0)),
        ("10_carro_base_lm10uu", carriage_base, (0, 0, 0)),
        ("11_carro_mesa_elevadora_z", z_table, (0, 0, 0)),
        ("12_carro_tope_lateral_x", x_fence, (90, 0, 0)),
        ("13_carro_puente_prensa", clamp_bridge, (0, 0, 0)),
        ("14_suplemento_bloque_v90", vblock_acc, (0, 90, 0)),
        ("15_volante_m6_graduado", build_handwheel("15_volante_m6_graduado"), (0, 0, 0)),
        ("16_prueba_tolerancias_10min", tol_coupon, (0, 0, 0)),
    ]
    for stem, solid, rot_xyz in print_specs:
        oriented = solid.rotate(Axis.X, rot_xyz[0]).rotate(Axis.Y, rot_xyz[1]).rotate(Axis.Z, rot_xyz[2])
        bb = oriented.bounding_box()
        centered = oriented.translate((
            -0.5 * (bb.min.X + bb.max.X),
            -0.5 * (bb.min.Y + bb.max.Y),
            -bb.min.Z,
        ))
        export_stl(centered, str(stl_dir / f"{stem}.stl"))

# Main assembly returned to GemCAD
result = Compound(children=printable_parts + reference_hw, label="dremel_4250_assembly")
