"""
Soporte Horizontal Modular / Mini-Torno para Dremel 4250 (Bambu Lab A1 - PETG)
==============================================================================
Rev 3 — Support-Free Printability Redesign on top of Rev 2 (`rev2-styling`):
  - True Dremel 4250 superellipse profile (p = 2.35, verified from front_1..3.jpg)
  - Authentic Dremel Workstation 220 / Multi-Vise 2500 industrial styling
  - Zero-support flat-on-bed design across all 17 printable parts:
      * 01/03/06: -X face 100% coplanar flat; prints lying on -X (bores vertical!)
      * 08:       -X face 100% coplanar flat across sleeves + truss + 623ZZ boss
      * 10:       Flat full-footprint belly (Z=4.5 mm) with 45° lightening tunnel,
                  open-end recoverable 45° teardrop LM10UU bores, vertical top
                  pinch slits, self-supporting lower Z-arm (redundant upper Z-arm removed)
      * 11:       45° self-supporting underside ramp under X-thrust block
      * 12:       11 mm reinforced fence with Ø6.4 mm +Y-peaked teardrop steel-rod bore
  - GEMCAD_EXPORT_STLS defaults to "1" (Rev 3 verified & exported to exports/stl_bambu_a1/)

Coordinate System:
  X : longitudinal along twin Ø10 mm rails (0 = Dremel rear, 450 = rear block)
  Y : transverse (0 = spindle axis, -40 = operator/front rail, +40 = back rail)
  Z : vertical above flat workshop base (Z = 0 = top of plywood/steel base)
"""

from pathlib import Path
import os
import math
from build123d import *

# ==============================================================================
# 1. PARAMETROS GLOBALES (MEDIDAS VERIFICADAS Y TOLERANCIAS FDM PETG)
# ==============================================================================

# --- Paleta industrial estilo Dremel Workstation 220 / Multi-Vise 2500 ---
COL_SLATE = Color("#2D333B")   # Bases estructurales, cuna y carro
COL_BLUE = Color("#0066B2")    # Abrazaderas superiores, puente guía, prensa, V-block
COL_ORANGE = Color("#E85D04")  # Mandos interactivos (volantes, tope, regla X)

# --- Bancada y guías lineales HTA3D (≤ 20 €) ---
RAIL_LENGTH = 450.0
RAIL_DIA = 10.0
RAIL_R = RAIL_DIA / 2.0
RAIL_Y = 40.0                  # Ejes en Y = ±40.0 mm (separación 80 mm)
Z_RAIL = 18.0                  # Altura del eje de las varillas sobre base Z=0
Z_SPINDLE = 72.0               # Altura del eje de la broca sobre base Z=0

# --- Rodamientos ---
LM10UU_ID = 10.0
LM10UU_OD = 19.0
LM10UU_L = 29.0

B623ZZ_ID = 3.0
B623ZZ_OD = 10.0
B623ZZ_W = 4.0                 # 2× apilados = 8.0 mm de guiado giratorio

# --- Dremel 4250 (EZ Twist puesta, fotos 105 mm + frontales 1..3) ---
# Abrazadera delantera C1: cuello cilíndrico EZ Twist (X_dremel = 16..30 mm)
C1_BORE_DIA = 26.8
C1_OUTER_R = 21.5              # Arco concéntrico (pared 8.1 mm)
C1_X_CENTER = 129.0            # Punta pinza en X = 129 + 23 = 152.0 mm
C1_CLAMP_W = 14.0              # X = 122..136 mm (libre de tuerca y bloqueo eje)
C1_BASE_W = 22.0               # X = 122..144 mm (flush con -X=122.0 para imprimir plana!)
C1_SPLIT_GAP = 2.5
C1_BOLT_Y = 21.0               # 2× insertos M4*6*6

# Abrazadera trasera C2: cuerpo central sólido "4250" (X_dremel = 117..139 mm)
C2_X_CENTER = 24.0             # Distancia C1-C2 = 105.0 mm exactos
C2_CLAMP_W = 22.0              # X = 13..35 mm (tras interruptor 107, antes rejilla 148)
C2_BASE_W = 24.0               # X = 12..36 mm
C2_BORE_W = 50.4               # Ancho horizontal (superior.JPG)
C2_BORE_H = 57.6               # Alto vertical (lateral.JPG)
C2_BORE_P = 2.35               # Exponente superelipse verificado en front_2/front_3.jpg
C2_OUTER_WALL = 8.5            # Pared concéntrica uniforme alrededor de la superelipse
C2_OUTER_W = C2_BORE_W + 2.0 * C2_OUTER_WALL   # 67.4 mm
C2_OUTER_H = C2_BORE_H + 2.0 * C2_OUTER_WALL   # 74.6 mm
C2_Z_OFFSET = 1.4              # Centro cuerpo Dremel +1.4 mm sobre eje broca
C2_SPLIT_GAP = 2.5
C2_BOLT_Y = 34.0               # 2× M4*6*6 tapa + 2× M4*6*6 calibración ±2 mm

COLLET_TIP_X = C1_X_CENTER + 23.0  # 152.0 mm

# --- Insertos térmicos de latón reales (kit Brass Hot Melt Nut) ---
M4_6_PILOT_D = 5.4             # M4*6*6 (OD 6 mm, L 6 mm) -> 8 uds usadas / 10
M4_6_PILOT_H = 7.5
M4_4_PILOT_D = 5.4             # M4*4*6 (OD 6 mm, L 4 mm) -> 2 uds usadas / 10
M4_4_PILOT_H = 5.5
M3_6_PILOT_D = 4.4             # M3*6*5 (OD 5 mm, L 6 mm) -> 13 uds usadas / 20
M3_6_PILOT_H = 7.5

# --- Tornillería M6 (husillos X y Z, paso 1.0 mm/vuelta) ---
M6_CLEAR_D = 6.4
M6_NUT_AF = 10.3               # Tuerca hexagonal M6 (entrecaras 10 mm + 0.3 holgura)
M6_NUT_H = 5.4

# --- Tolerancias FDM PETG (Bambu Lab A1, boquilla 0.4 mm) ---
CLR_SLIP_RADIAL = 0.15         # Casquillos PETG deslizantes sobre varilla Ø10
CLR_DOVETAIL = 0.25            # Holgura por cara en colas de milano 60°
CLR_BEARING_FIT = 0.10         # Ajuste rodamiento 623ZZ / LM10UU
MOUNT_HOLE_D = 4.5             # Fijación a tablero base (tornillos madera/M4)

# --- Carro móvil (abierto por detrás para listones largos) ---
CAR_X_START = 290.0
CAR_X_LEN = 110.0              # X = 290..400 mm
CAR_X_CENTER = CAR_X_START + CAR_X_LEN / 2.0  # 345.0 mm
LM10UU_X1 = 304.6              # 290.1..319.1 mm (open-end slide-in from -X)
LM10UU_X2 = 385.4              # 370.9..399.9 mm (open-end slide-in from +X)
CAR_BELLY_Z = 4.5              # Panza plana 100% apoyada al imprimir (4.5 mm libre sobre base)
CAR_DECK_Z_TOP = 35.0
PILLAR_X_W = 38.0              # X = 326..364 mm
PILLAR_INNER_Y = 36.0          # Corredor totalmente abierto: 72 mm de ancho
PILLAR_OUTER_Y = 50.0          # Pared maciza 14 mm (9 mm tras ranura dovetail)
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
FENCE_THK = 11.0
FENCE_H = 14.0                            # Z = 64.5..78.5 mm (bajo puente prensa)
STEEL_ROD_BORE_D = M6_CLEAR_D             # Ø6.4 mm (varilla lisa Ø6 o roscada M6 sobrante)
STEEL_ROD_BORE_Y = FENCE_INNER_Y + 4.9    # +19.9 mm (pared -Y 1.70 mm, pico +Y 1.57 mm)
STEEL_ROD_BORE_Z = TABLE_TOP_Z + FENCE_H / 2.0  # 71.5 mm (paredes sup/inf 3.80 mm)

# Puente guía deslizante (2× 623ZZ apilados, -X=240.0 coplanar flush!)
GUIDE_X_FACE = 240.0                      # Cara plana -X apoyada entera sobre cama
GUIDE_X_CENTER = 250.0                    # Mangas 240..260, arco/boss 240..254, bolsillo 246..254
GUIDE_SLEEVE_L = 20.0                     # X = 240..260 mm
GUIDE_ARCH_THK = 14.0                     # X = 240..254 mm

# Bloque trasero de varillas
REAR_X_START = 432.0
REAR_X_END = 450.0


# ==============================================================================
# 2. FUNCIONES AUXILIARES DE GEOMETRIA
# ==============================================================================

def superellipse_points_2d(w: float, h: float, p: float = 2.35, n_pts: int = 96):
    """Centered Lamé superellipse (|y/a|^p + |z/b|^p = 1) vertices."""
    a = w / 2.0
    b = h / 2.0
    exp = 2.0 / p
    pts = []
    for k in range(n_pts):
        t = 2.0 * math.pi * k / n_pts
        ct = math.cos(t)
        st = math.sin(t)
        y = a * (1.0 if ct >= 0.0 else -1.0) * (abs(ct) ** exp)
        z = b * (1.0 if st >= 0.0 else -1.0) * (abs(st) ** exp)
        pts.append((y, z))
    return pts


def make_superellipse_prism_x(x_start: float, x_end: float, z_center: float,
                              w: float, h: float, p: float = 2.35,
                              n_pts: int = 96) -> Solid:
    """Smooth superellipse solid extruded along +X from x_start to x_end."""
    pts = [(y, z_center + z) for (y, z) in superellipse_points_2d(w, h, p, n_pts)]
    with BuildPart(mode=Mode.PRIVATE) as bp:
        with BuildSketch(Plane.YZ.offset(x_start)) as sk:
            with BuildLine():
                Polyline(*pts, close=True)
            make_face()
        extrude(sk.sketch, amount=x_end - x_start)
    return bp.part


def make_teardrop_bore_x(x_start: float, x_end: float, yc: float, zc: float,
                         r: float, n_pts: int = 48, apex_dir: str = "+z") -> Solid:
    """Support-free horizontal cylindrical bore along +X with 45° peaked teardrop roof.
    apex_dir='+z' (default) peaks upward along +Z; apex_dir='+y' peaks along +Y
    (points straight up on the build plate for parts rotated Rx(+90°))."""
    pts = []
    if apex_dir == "+y":
        ang_start = math.radians(45.0)
        ang_end = math.radians(315.0)
        apex_pt = (yc + r * math.sqrt(2.0), zc)
    else:
        ang_start = math.radians(45.0)
        ang_end = math.radians(-225.0)
        apex_pt = (yc, zc + r * math.sqrt(2.0))
    for k in range(n_pts + 1):
        a = ang_start + (ang_end - ang_start) * k / n_pts
        pts.append((yc + r * math.cos(a), zc + r * math.sin(a)))
    pts.append(apex_pt)
    with BuildPart(mode=Mode.PRIVATE) as bp:
        with BuildSketch(Plane.YZ.offset(x_start)) as sk:
            with BuildLine():
                Polyline(*pts, close=True)
            make_face()
        extrude(sk.sketch, amount=x_end - x_start)
    return bp.part


def make_rod_block_lower(x_start: float, x_end: float, half_y: float = 66.0,
                         top_z: float = 32.0, add_mount_holes: bool = True,
                         add_pinch: bool = True) -> Solid:
    """Architectural A-frame lower rail block whose -X face is 100% flat coplanar
    (prints lying on -X with zero supports and vertical Ø10 bores!).
    Recessed styling panel placed on +X face ONLY."""
    x_len = x_end - x_start
    xc = 0.5 * (x_start + x_end)
    flange_h = 12.0
    pts = [
        (-half_y, 0.0),
        (half_y, 0.0),
        (half_y, flange_h),
        (half_y - 12.0, flange_h),
        (half_y - 12.0, top_z - 6.0),
        (half_y - 18.0, top_z),
        (-(half_y - 18.0), top_z),
        (-(half_y - 12.0), top_z - 6.0),
        (-(half_y - 12.0), flange_h),
        (-half_y, flange_h),
    ]
    with BuildPart(mode=Mode.PRIVATE) as bp:
        with BuildSketch(Plane.YZ.offset(x_start)) as sk:
            with BuildLine():
                Polyline(*pts, close=True)
            make_face()
        extrude(sk.sketch, amount=x_len)
        # Subtle 1.2 mm recessed Dremel styling panel on +X face ONLY (-X stays 100% flat bed face!)
        with Locations((x_end - 0.6, 0.0, 8.5)):
            Box(1.3, 42.0, 9.0, mode=Mode.SUBTRACT)
        # Twin Ø10.0 mm rod bores
        for sy in (-1, 1):
            with Locations((xc, sy * RAIL_Y, Z_RAIL)):
                Cylinder(radius=RAIL_R, height=x_len + 2.0,
                         rotation=(0, 90, 0), mode=Mode.SUBTRACT)
            if add_pinch:
                slit_y0 = sy * (RAIL_Y + 4.0)
                slit_y1 = sy * (half_y - 12.0)
                sy_c = 0.5 * (slit_y0 + slit_y1)
                sy_w = abs(slit_y1 - slit_y0) + 2.0
                with Locations((xc, sy_c, Z_RAIL)):
                    Box(x_len + 1.0, sy_w, 2.0, mode=Mode.SUBTRACT)
                py = sy * (RAIL_Y + 9.0)
                with Locations((xc, py, top_z - 7.5)):
                    Cylinder(radius=1.7, height=16.0, mode=Mode.SUBTRACT)
                with Locations((xc, py, top_z - 2.0)):
                    Cylinder(radius=3.1, height=4.5, mode=Mode.SUBTRACT)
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


def make_dovetail_xz_cut(xc: float, y_start: float, y_end: float, z_top: float,
                         base_w: float = 18.0, depth: float = 5.0,
                         clearance: float = 0.0, trim_bottom: float = 0.0) -> Solid:
    """Explicit 60° dovetail prism plunging along -Z from z_top, running Y=y_start..y_end."""
    flare = depth / math.tan(math.radians(60.0))
    hw_wide = base_w / 2.0 - clearance
    hw_neck = max(1.0, hw_wide - flare)
    z_bot_full = z_top - depth
    z_bot_trim = z_bot_full + trim_bottom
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
# 3. CONSTRUCCION DE PIEZAS IMPRIMIBLES (PETG — ESTILO DREMEL REV 3 ZERO-SUPPORT)
# ==============================================================================

def build_c1_front_clamp():
    """01_cabezal_delantero_base (-X=122.0 flat bed face!) + 02_cabezal_delantero_tapa."""
    x0 = C1_X_CENTER - C1_CLAMP_W / 2.0          # 122.0 mm (coplanar with base -X!)
    base_x1 = x0 + C1_BASE_W                      # 144.0 mm
    z_split_lo = Z_SPINDLE - C1_SPLIT_GAP / 2.0   # 70.75
    z_split_hi = Z_SPINDLE + C1_SPLIT_GAP / 2.0   # 73.25
    ear_hw = 27.5
    cap_cb_z = 80.5

    # Lower block flush with tower -X = 122.0 mm -> 100% flat bed face!
    base_lower = make_rod_block_lower(x0, base_x1, half_y=66.0, top_z=32.0)

    with BuildPart() as bp_base:
        add(base_lower)
        # Tapered architectural trapezoidal tower (X = 122..136 mm, flush -X)
        tower_pts = [
            (-32.0, 32.0),
            (32.0, 32.0),
            (ear_hw, z_split_lo),
            (-ear_hw, z_split_lo),
        ]
        with BuildSketch(Plane.YZ.offset(x0)) as sk_tw:
            with BuildLine():
                Polyline(*tower_pts, close=True)
            make_face()
        extrude(sk_tw.sketch, amount=C1_CLAMP_W)
        # Single clean 45° ramped gusset on +X side (X = 136..144 mm, prints upright!)
        with BuildSketch(Plane.XZ.offset(-22.0)) as sk_g:
            Polygon((x0 + C1_CLAMP_W, 32.0), (base_x1, 32.0),
                    (x0 + C1_CLAMP_W, 40.0), align=None)
        extrude(sk_g.sketch, amount=44.0)
        # Styling lightening bore on lower front tower (vertical when printed flat on -X!)
        with Locations((C1_X_CENTER, 0, 45.0)):
            Cylinder(radius=7.5, height=C1_CLAMP_W + 2.0, rotation=(0, 90, 0),
                     mode=Mode.SUBTRACT)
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
    c1_base.color = COL_SLATE

    # 02 Concentric circular horseshoe cap (prints flat on -X face!)
    with BuildPart() as bp_cap:
        with Locations((C1_X_CENTER, 0, Z_SPINDLE)):
            Cylinder(radius=C1_OUTER_R, height=C1_CLAMP_W, rotation=(0, 90, 0))
        with Locations((C1_X_CENTER, 0, z_split_hi + (cap_cb_z - z_split_hi) / 2.0)):
            Box(C1_CLAMP_W, ear_hw * 2.0, cap_cb_z - z_split_hi)
        with Locations((C1_X_CENTER, 0, z_split_hi - 25.0)):
            Box(C1_CLAMP_W + 4.0, 80.0, 50.0, mode=Mode.SUBTRACT)
        for sy in (-1, 1):
            with Locations((C1_X_CENTER, sy * (ear_hw - 1.5), cap_cb_z)):
                Box(C1_CLAMP_W + 2.0, 3.5, 3.0, rotation=(sy * 45.0, 0, 0),
                    mode=Mode.SUBTRACT)
        with Locations((C1_X_CENTER, 0, Z_SPINDLE)):
            Cylinder(radius=C1_BORE_DIA / 2.0, height=C1_CLAMP_W + 4.0,
                     rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        for sy in (-1, 1):
            with Locations((C1_X_CENTER, sy * C1_BOLT_Y, z_split_hi + 10.0)):
                Cylinder(radius=2.25, height=22.0, mode=Mode.SUBTRACT)
            with Locations((C1_X_CENTER, sy * C1_BOLT_Y, cap_cb_z + 10.0)):
                Cylinder(radius=4.1, height=20.0, mode=Mode.SUBTRACT)
    c1_cap = bp_cap.part
    c1_cap.label = "02_cabezal_delantero_tapa"
    c1_cap.color = COL_BLUE

    return c1_base, c1_cap


def build_c2_rear_clamp():
    """03_cabezal_trasero_base (-X=12.0 flat bed face!) + 04 cradle + 05 superellipse cap."""
    base_x0 = C2_X_CENTER - C2_BASE_W / 2.0     # 12.0 mm
    base_x1 = C2_X_CENTER + C2_BASE_W / 2.0     # 36.0 mm
    x0 = C2_X_CENTER - C2_CLAMP_W / 2.0         # 13.0 mm
    x1 = C2_X_CENTER + C2_CLAMP_W / 2.0         # 35.0 mm
    z_d2 = Z_SPINDLE + C2_Z_OFFSET              # 73.4 mm
    z_split_lo = z_d2 - C2_SPLIT_GAP / 2.0      # 72.15 mm
    z_split_hi = z_d2 + C2_SPLIT_GAP / 2.0      # 74.65 mm
    z_deck = 38.0
    ear_hw = 42.0
    cap_cb_z = 85.0

    base_lower = make_rod_block_lower(base_x0, base_x1, half_y=66.0, top_z=32.0)

    with BuildPart() as bp_base:
        add(base_lower)
        # Raised calibration deck FULL WIDTH (X = 12..36 mm) -> -X=12.0 is 100% flat!
        deck_pts = [
            (-45.0, 32.0),
            (45.0, 32.0),
            (42.0, z_deck),
            (-42.0, z_deck),
        ]
        with BuildSketch(Plane.YZ.offset(base_x0)) as sk_dk:
            with BuildLine():
                Polyline(*deck_pts, close=True)
            make_face()
        extrude(sk_dk.sketch, amount=C2_BASE_W)
        for sy in (-1, 1):
            with Locations((C2_X_CENTER, sy * C2_BOLT_Y, z_deck - M4_6_PILOT_H / 2.0)):
                Cylinder(radius=M4_6_PILOT_D / 2.0, height=M4_6_PILOT_H + 0.1,
                         mode=Mode.SUBTRACT)
    c2_base = bp_base.part
    c2_base.label = "03_cabezal_trasero_base"
    c2_base.color = COL_SLATE

    outer_shell = lambda: make_superellipse_prism_x(
        x0, x1, z_d2, C2_OUTER_W, C2_OUTER_H, p=C2_BORE_P
    )
    inner_cutter = lambda: make_superellipse_prism_x(
        x0 - 2.0, x1 + 2.0, z_d2, C2_BORE_W, C2_BORE_H, p=C2_BORE_P
    )

    with BuildPart() as bp_cradle:
        insert(outer_shell())
        with Locations((C2_X_CENTER, 0, z_deck + 3.0)):
            Box(C2_CLAMP_W, ear_hw * 2.0, 6.0)
        with Locations((C2_X_CENTER, 0, 62.0 + (z_split_lo - 62.0) / 2.0)):
            Box(C2_CLAMP_W, ear_hw * 2.0, z_split_lo - 62.0)
        with Locations((C2_X_CENTER, 0, z_deck - 25.0)):
            Box(C2_CLAMP_W + 4.0, 110.0, 50.0, mode=Mode.SUBTRACT)
        with Locations((C2_X_CENTER, 0, z_split_lo + 25.0)):
            Box(C2_CLAMP_W + 4.0, 110.0, 50.0, mode=Mode.SUBTRACT)
        insert(inner_cutter(), mode=Mode.SUBTRACT)
        for sy in (-1, 1):
            with BuildSketch(Plane.XY.offset(z_deck - 0.5)) as sk_slot:
                with Locations((C2_X_CENTER, sy * C2_BOLT_Y)):
                    SlotOverall(8.4, 4.4, rotation=90)
            extrude(sk_slot.sketch, amount=7.5, mode=Mode.SUBTRACT)
            with Locations((C2_X_CENTER, sy * C2_BOLT_Y, z_split_lo - M4_6_PILOT_H / 2.0)):
                Cylinder(radius=M4_6_PILOT_D / 2.0, height=M4_6_PILOT_H + 0.1,
                         mode=Mode.SUBTRACT)
    c2_cradle = bp_cradle.part
    c2_cradle.label = "04_cabezal_trasero_cuna_ajustable"
    c2_cradle.color = COL_SLATE

    with BuildPart() as bp_cap:
        insert(outer_shell())
        with Locations((C2_X_CENTER, 0, z_split_hi + (cap_cb_z - z_split_hi) / 2.0)):
            Box(C2_CLAMP_W, ear_hw * 2.0, cap_cb_z - z_split_hi)
        with Locations((C2_X_CENTER, 0, z_split_hi - 25.0)):
            Box(C2_CLAMP_W + 4.0, 110.0, 50.0, mode=Mode.SUBTRACT)
        insert(inner_cutter(), mode=Mode.SUBTRACT)
        for sy in (-1, 1):
            with Locations((C2_X_CENTER, sy * C2_BOLT_Y, z_split_hi + 12.0)):
                Cylinder(radius=2.25, height=26.0, mode=Mode.SUBTRACT)
            with Locations((C2_X_CENTER, sy * C2_BOLT_Y, cap_cb_z + 15.0)):
                Cylinder(radius=4.1, height=30.0, mode=Mode.SUBTRACT)
    c2_cap = bp_cap.part
    c2_cap.label = "05_cabezal_trasero_tapa"
    c2_cap.color = COL_BLUE

    return c2_base, c2_cradle, c2_cap


def build_rear_rod_block():
    """06_bloque_trasero_varillas (-X=432.0 flat bed face, zero supports!)."""
    blk = make_rod_block_lower(REAR_X_START, REAR_X_END, half_y=66.0, top_z=34.0)
    with BuildPart() as bp:
        add(blk)
        arch_pts = [
            (-26.0, 35.0),
            (26.0, 35.0),
            (26.0, 22.0),
            (18.0, 16.0),
            (-18.0, 16.0),
            (-26.0, 22.0),
        ]
        with BuildSketch(Plane.YZ.offset(REAR_X_START - 1.0)) as sk_a:
            with BuildLine():
                Polyline(*arch_pts, close=True)
            make_face()
        extrude(sk_a.sketch, amount=REAR_X_END - REAR_X_START + 2.0, mode=Mode.SUBTRACT)
    rear = bp.part
    rear.label = "06_bloque_trasero_varillas"
    rear.color = COL_SLATE
    return rear


def build_depth_stop():
    """07_tope_profundidad — sleek teardrop split collar in high-vis Dremel orange."""
    xc = 164.0
    width = 12.0
    with BuildPart() as bp:
        with Locations((xc, RAIL_Y, Z_RAIL)):
            Cylinder(radius=12.5, height=width, rotation=(0, 90, 0))
        with Locations((xc, RAIL_Y + 14.0, Z_RAIL)):
            Cylinder(radius=7.5, height=width, rotation=(0, 90, 0))
        with Locations((xc, RAIL_Y + 7.5, Z_RAIL)):
            Box(width, 13.0, 15.0)
        with Locations((xc, RAIL_Y + 6.0, 2.5)):
            Box(width + 2.0, 50.0, 6.0, mode=Mode.SUBTRACT)
        with Locations((xc, RAIL_Y, Z_RAIL)):
            Cylinder(radius=RAIL_R, height=width + 2.0, rotation=(0, 90, 0),
                     mode=Mode.SUBTRACT)
        with Locations((xc, RAIL_Y + 13.5, Z_RAIL)):
            Box(width + 2.0, 19.0, 2.0, mode=Mode.SUBTRACT)
        with Locations((xc, RAIL_Y + 14.0, Z_RAIL + 4.5)):
            Cylinder(radius=1.7, height=10.0, mode=Mode.SUBTRACT)
        with Locations((xc, RAIL_Y + 14.0, Z_RAIL - 1.0 - M3_6_PILOT_H / 2.0)):
            Cylinder(radius=M3_6_PILOT_D / 2.0, height=M3_6_PILOT_H, mode=Mode.SUBTRACT)
    stop = bp.part
    stop.label = "07_tope_profundidad"
    stop.color = COL_ORANGE
    return stop


def build_guide_bridge():
    """08_puente_guia_broca (-X=240.0 100% coplanar flush across sleeves, truss & boss!)
    + 09_puente_guia_tapa_623zz."""
    z_sleeve = Z_RAIL - CLR_SLIP_RADIAL            # 17.85 mm (exact top tangency)
    sleeve_r_in = RAIL_R + CLR_SLIP_RADIAL         # 5.15 mm (Ø10.30 mm PETG slip bore)
    sleeve_r_out = 10.0
    bearing_pocket_r = (B623ZZ_OD + CLR_BEARING_FIT) / 2.0  # 5.05 mm (Ø10.10 mm)
    cap_x0 = GUIDE_X_CENTER + 4.0                  # 254.0 mm
    cap_thk = 4.0                                  # X = 254..258 mm

    with BuildPart() as bp_body:
        # Twin sliding sleeves flush at -X = 240.0 (X = 240..260 mm)
        for sy in (-1, 1):
            with Locations((GUIDE_X_FACE + GUIDE_SLEEVE_L / 2.0, sy * RAIL_Y, z_sleeve)):
                Cylinder(radius=sleeve_r_out, height=GUIDE_SLEEVE_L,
                         rotation=(0, 90, 0))
        # Tapered sculptural A-frame truss arch flush at -X = 240.0 (X = 240..254 mm)
        arch_pts = [
            (-RAIL_Y + 2.0, 15.5),
            (RAIL_Y - 2.0, 15.5),
            (RAIL_Y - 2.0, 27.0),
            (18.5, 62.0),
            (18.5, 72.0),
            (-18.5, 72.0),
            (-18.5, 62.0),
            (-RAIL_Y + 2.0, 27.0),
        ]
        with BuildSketch(Plane.YZ.offset(GUIDE_X_FACE)) as sk_arch:
            with BuildLine():
                Polyline(*arch_pts, close=True)
            make_face()
        extrude(sk_arch.sketch, amount=GUIDE_ARCH_THK)
        # Centered chamfered truss weight-relief window
        win_pts = [
            (-15.0, 28.0),
            (15.0, 28.0),
            (10.0, 48.0),
            (-10.0, 48.0),
        ]
        with BuildSketch(Plane.YZ.offset(GUIDE_X_FACE - 1.0)) as sk_w:
            with BuildLine():
                Polyline(*win_pts, close=True)
            make_face()
        extrude(sk_w.sketch, amount=GUIDE_ARCH_THK + 2.0, mode=Mode.SUBTRACT)
        # Upper round bearing boss flush at -X = 240.0 (X = 240..254 mm)
        with Locations((GUIDE_X_FACE + GUIDE_ARCH_THK / 2.0, 0, Z_SPINDLE)):
            Cylinder(radius=16.0, height=GUIDE_ARCH_THK, rotation=(0, 90, 0))
        # Side ear bosses for cap retainer M3*6*5 inserts (X = 240..254 mm)
        for sy in (-1, 1):
            with Locations((GUIDE_X_FACE + GUIDE_ARCH_THK / 2.0, sy * 12.5, Z_SPINDLE)):
                Cylinder(radius=5.5, height=GUIDE_ARCH_THK, rotation=(0, 90, 0))
        # Subtract sliding rail slip bores (Ø10.30 mm)
        for sy in (-1, 1):
            with Locations((GUIDE_X_FACE + GUIDE_SLEEVE_L / 2.0, sy * RAIL_Y, z_sleeve)):
                Cylinder(radius=sleeve_r_in, height=GUIDE_SLEEVE_L + 4.0,
                         rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        # Subtract 623ZZ bearing pocket from +X side (X = 246..254 mm)
        with Locations((GUIDE_X_CENTER, 0, Z_SPINDLE)):
            Cylinder(radius=bearing_pocket_r, height=2.0 * B623ZZ_W,
                     rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        # Through drill clearance bore on -X shoulder (Ø6.5 mm, 6 mm thick backing wall)
        with Locations((GUIDE_X_FACE + 3.0, 0, Z_SPINDLE)):
            Cylinder(radius=3.25, height=10.0, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        # 2× M3*6*5 heat-set insert pilots at +X face (Y = ±12.5 mm)
        for sy in (-1, 1):
            with Locations((cap_x0 - M3_6_PILOT_H / 2.0, sy * 12.5, Z_SPINDLE)):
                Cylinder(radius=M3_6_PILOT_D / 2.0, height=M3_6_PILOT_H + 0.1,
                         rotation=(0, 90, 0), mode=Mode.SUBTRACT)
    body = bp_body.part
    body.label = "08_puente_guia_broca"
    body.color = COL_BLUE

    with BuildPart() as bp_cap:
        with BuildSketch(Plane.YZ.offset(cap_x0)) as sk_c:
            with Locations((0, Z_SPINDLE)):
                RectangleRounded(36.0, 14.0, 6.5)
        extrude(sk_c.sketch, amount=cap_thk)
        with Locations((cap_x0 + cap_thk / 2.0, 0, Z_SPINDLE)):
            Cylinder(radius=9.5, height=cap_thk, rotation=(0, 90, 0))
        with Locations((cap_x0 + cap_thk / 2.0, 0, Z_SPINDLE)):
            Cylinder(radius=3.25, height=cap_thk + 2.0, rotation=(0, 90, 0),
                     mode=Mode.SUBTRACT)
        for sy in (-1, 1):
            with Locations((cap_x0 + cap_thk / 2.0, sy * 12.5, Z_SPINDLE)):
                Cylinder(radius=1.7, height=cap_thk + 2.0, rotation=(0, 90, 0),
                         mode=Mode.SUBTRACT)
    cap = bp_cap.part
    cap.label = "09_puente_guia_tapa_623zz"
    cap.color = COL_BLUE

    return body, cap


def build_carriage_base():
    """10_carro_base_lm10uu — ZERO-SUPPORT Rev 3 redesign:
    Flat full-footprint belly (Z=4.5 mm) with 45° peaked lightening tunnel,
    open-end recoverable LM10UU teardrop bores (insert/remove after printing!),
    vertical top pinch slits with horizontal M3 clamps, self-supporting lower
    Z-leadscrew arm (redundant floating upper Z-arm deleted)."""
    belly_h = CAR_DECK_Z_TOP - CAR_BELLY_Z  # 30.5 mm (Z = 4.5..35.0 mm)
    with BuildPart() as bp:
        # Solid flat-bottomed chassis deck (X=290..400, Y=-54.5..+54.5, Z=4.5..35.0 mm)
        with Locations((CAR_X_CENTER, 0, CAR_BELLY_Z + belly_h / 2.0)):
            Box(CAR_X_LEN, 109.0, belly_h)
        # Zero-overhang 45° peaked longitudinal lightening tunnel (X=288..402, Y=±14, Z=4..29)
        tunnel_pts = [
            (-14.0, CAR_BELLY_Z - 0.5),
            (14.0, CAR_BELLY_Z - 0.5),
            (14.0, 15.0),
            (0.0, 29.0),
            (-14.0, 15.0),
        ]
        with BuildSketch(Plane.YZ.offset(CAR_X_START - 2.0)) as sk_tun:
            with BuildLine():
                Polyline(*tunnel_pts, close=True)
            make_face()
        extrude(sk_tun.sketch, amount=CAR_X_LEN + 4.0, mode=Mode.SUBTRACT)
        # Decorative 45° upper chamfers along outer edges (clear of pillars)
        for sy in (-1, 1):
            for bx in (LM10UU_X1, LM10UU_X2):
                with Locations((bx, sy * 54.5, CAR_DECK_Z_TOP)):
                    Box(LM10UU_L + 6.0, 4.0, 4.0, rotation=(45.0, 0, 0),
                        mode=Mode.SUBTRACT)
        # Twin vertical Z-pillars outside wood corridor (Y = ±36..±50 mm, X = 326..364 mm)
        pillar_h = PILLAR_TOP_Z - CAR_DECK_Z_TOP
        for sy in (-1, 1):
            with Locations((CAR_X_CENTER, sy * 0.5 * (PILLAR_INNER_Y + PILLAR_OUTER_Y),
                            CAR_DECK_Z_TOP + pillar_h / 2.0)):
                Box(PILLAR_X_W, PILLAR_OUTER_Y - PILLAR_INNER_Y, pillar_h)
            for sx in (-1, 1):
                with Locations((CAR_X_CENTER + sx * (PILLAR_X_W / 2.0 + 7.0),
                                sy * 0.5 * (PILLAR_INNER_Y + PILLAR_OUTER_Y),
                                CAR_DECK_Z_TOP + 7.0)):
                    Box(14.0, PILLAR_OUTER_Y - PILLAR_INNER_Y, 14.0)
                with Locations((CAR_X_CENTER + sx * (PILLAR_X_W / 2.0),
                                sy * 0.5 * (PILLAR_INNER_Y + PILLAR_OUTER_Y),
                                PILLAR_TOP_Z)):
                    Box(4.0, 16.0, 4.0, rotation=(0, 45.0, 0), mode=Mode.SUBTRACT)
            for fx in (-11.0, 11.0):
                with Locations((CAR_X_CENTER + fx, sy * (PILLAR_OUTER_Y - 0.6), 59.0)):
                    Box(4.0, 1.4, 30.0, mode=Mode.SUBTRACT)
        # Self-supporting lower Z-leadscrew thrust block sitting FLAT on Z = 4.5 mm!
        with Locations((Z_SCREW_X, Z_SCREW_Y, CAR_BELLY_Z + belly_h / 2.0)):
            Box(24.0, 22.0, belly_h)
        # Raised horizontal M3 pinch ear bosses above vertical LM10UU slits (Z=35..39 mm)
        for sy in (-1, 1):
            for bx in (LM10UU_X1, LM10UU_X2):
                with Locations((bx, sy * RAIL_Y, CAR_DECK_Z_TOP + 2.0)):
                    Box(24.0, 22.0, 4.0)
        # Side-open wrench access pocket (45° peaked roof!) for bottom M6 thrust nut
        nut_win_pts = [
            (Z_SCREW_X - 7.0, CAR_BELLY_Z - 0.5),
            (Z_SCREW_X + 7.0, CAR_BELLY_Z - 0.5),
            (Z_SCREW_X + 7.0, 18.0),
            (Z_SCREW_X, 25.0),
            (Z_SCREW_X - 7.0, 18.0),
        ]
        with BuildSketch(Plane.XZ.offset(71.5)) as sk_nw:
            with BuildLine():
                Polyline(*nut_win_pts, close=True)
            make_face()
        extrude(sk_nw.sketch, amount=-20.0, mode=Mode.SUBTRACT)
        # Support-free 45° teardrop rod through-bores & open-end recoverable LM10UU pockets
        for sy in (-1, 1):
            insert(make_teardrop_bore_x(CAR_X_START - 2.0, CAR_X_START + CAR_X_LEN + 2.0,
                                        sy * RAIL_Y, Z_RAIL, RAIL_R + 1.0),
                   mode=Mode.SUBTRACT)
            # Front (-X) open-end pocket: X = 289.0..319.2 (solid backstop shoulder at 319.2)
            # Rear  (+X) open-end pocket: X = 370.8..401.0 (solid backstop shoulder at 370.8)
            lm_pockets = [
                (LM10UU_X1, CAR_X_START - 1.0, LM10UU_X1 + LM10UU_L / 2.0 + 0.1, 289.0, 317.0),
                (LM10UU_X2, LM10UU_X2 - LM10UU_L / 2.0 - 0.1, CAR_X_START + CAR_X_LEN + 1.0, 373.0, 401.0),
            ]
            for bx, px0, px1, sx0, sx1 in lm_pockets:
                insert(make_teardrop_bore_x(px0, px1,
                                            sy * RAIL_Y, Z_RAIL,
                                            (LM10UU_OD + CLR_BEARING_FIT) / 2.0),
                       mode=Mode.SUBTRACT)
                # ZERO-OVERHANG vertical top pinch slit open cleanly to carriage end
                with Locations((0.5 * (sx0 + sx1), sy * RAIL_Y, 33.0)):
                    Box(sx1 - sx0, 2.0, 14.0, mode=Mode.SUBTRACT)
                # Horizontal M3 pinch bolt from outer face + M3*6*5 pilot on inner ear (Z=35.0 mm)
                with Locations((bx, sy * (RAIL_Y + 6.5), 35.0)):
                    Cylinder(radius=1.7, height=13.0, rotation=(90, 0, 0),
                             mode=Mode.SUBTRACT)
                with Locations((bx, sy * (RAIL_Y - 1.0 - M3_6_PILOT_H / 2.0), 35.0)):
                    Cylinder(radius=M3_6_PILOT_D / 2.0, height=M3_6_PILOT_H,
                             rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        # Vertical 60° female dovetail grooves on inner faces of twin pillars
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
        # Z-leadscrew vertical bore (Ø6.4 mm through top thrust deck Z=17.5..35.5 mm)
        with Locations((Z_SCREW_X, Z_SCREW_Y, 26.5)):
            Cylinder(radius=M6_CLEAR_D / 2.0, height=18.0, mode=Mode.SUBTRACT)
    base = bp.part
    base.label = "10_carro_base_lm10uu"
    base.color = COL_SLATE
    return base


def build_z_elevator_table():
    """11_carro_mesa_elevadora_z: flat z_bot=52.5 mm + 45° self-supporting ramp
    under +Y X-thrust block + engraved 5 mm metric scale ticks."""
    z_bot = TABLE_TOP_Z - TABLE_THK               # 52.5 mm
    xc_t = 0.5 * (TABLE_X_START + TABLE_X_END)    # 346.5 mm
    len_t = TABLE_X_END - TABLE_X_START           # 103.0 mm
    table_hw = PILLAR_INNER_Y - 0.3               # 35.7 mm

    with BuildPart() as bp:
        with Locations((xc_t, 0, z_bot + TABLE_THK / 2.0)):
            Box(len_t, table_hw * 2.0, TABLE_THK)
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
            with Locations((CAR_X_CENTER, sy * (table_hw + 0.15), z_bot + TABLE_THK / 2.0)):
                Box(12.6, 0.35, TABLE_THK)
        # Z-axis elevator nut arm flush on z_bot (Z=52.5..62.5 mm, 1.5 mm clear of -Y pillar)
        with Locations((CAR_X_CENTER, Z_SCREW_Y, z_bot + 5.0)):
            Box(22.0, 16.0, 10.0)
        with Locations((321.5, -49.0, z_bot + 5.0)):
            Box(7.0, 28.0, 10.0)
        with Locations((333.5, -58.0, z_bot + 5.0)):
            Box(29.0, 10.0, 10.0)
        # X-axis leadscrew thrust block with 45° self-supporting underside ramp (ZERO overhang!)
        with Locations((X_DOVE_CENTER, 39.85, TABLE_TOP_Z + 8.75)):
            Box(22.0, 8.3, 17.5)
        with BuildSketch(Plane.YZ.offset(X_DOVE_CENTER - 11.0)) as sk_xr:
            Polygon((35.7, z_bot + 3.0), (44.0, TABLE_TOP_Z), (35.7, TABLE_TOP_Z), align=None)
        extrude(sk_xr.sketch, amount=22.0)
        # Engraved 5 mm metric reference scale along front (-X) top lip
        for y_tick in range(-25, 26, 5):
            t_len = 6.0 if (y_tick % 10 == 0) else 3.5
            with Locations((TABLE_X_START + t_len / 2.0 + 0.5, float(y_tick),
                            TABLE_TOP_Z - 0.3)):
                Box(t_len, 0.8, 0.7, mode=Mode.SUBTRACT)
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
        with Locations((Z_SCREW_X, Z_SCREW_Y, z_bot + 5.0)):
            Cylinder(radius=M6_CLEAR_D / 2.0, height=14.0, mode=Mode.SUBTRACT)
        nut_z = make_hex_prism(M6_NUT_AF, M6_NUT_H).translate((Z_SCREW_X, Z_SCREW_Y, z_bot))
        add(nut_z, mode=Mode.SUBTRACT)
        with Locations((X_DOVE_CENTER, 39.85, X_SCREW_Z)):
            Cylinder(radius=M6_CLEAR_D / 2.0, height=14.0, rotation=(90, 0, 0),
                     mode=Mode.SUBTRACT)
        with Locations((TABLE_X_END - M4_4_PILOT_H / 2.0, -18.0, TABLE_TOP_Z - 3.5)):
            Cylinder(radius=M4_4_PILOT_D / 2.0, height=M4_4_PILOT_H + 0.2,
                     rotation=(0, 90, 0), mode=Mode.SUBTRACT)
        for sy in (-1, 1):
            with Locations((312.0, sy * 29.0, TABLE_TOP_Z - M4_6_PILOT_H / 2.0)):
                Cylinder(radius=M4_6_PILOT_D / 2.0, height=M4_6_PILOT_H + 0.1,
                         mode=Mode.SUBTRACT)
            with Locations((332.0, sy * 22.0, TABLE_TOP_Z - 2.5)):
                Cylinder(radius=2.1, height=5.2, mode=Mode.SUBTRACT)
    tbl = bp.part
    tbl.label = "11_carro_mesa_elevadora_z"
    tbl.color = COL_SLATE
    return tbl


def build_x_fence():
    """12_carro_tope_lateral_x: reinforced 11 mm thick 100 mm orange parallel fence
    with full-length Ø6.4 mm +Y-peaked teardrop bore for a round steel rod (Ø6 smooth or M6)."""
    xc_f = 0.5 * (TABLE_X_START + TABLE_X_END)    # 346.5 mm
    len_f = TABLE_X_END - TABLE_X_START - 3.0     # 100.0 mm
    boss_y0 = FENCE_INNER_Y + FENCE_THK           # +26.0 mm
    boss_thk = 8.0                                # Y = +26.0..+34.0 mm
    boss_yc = boss_y0 + boss_thk / 2.0            # +30.0 mm
    boss_y1 = boss_y0 + boss_thk                  # +34.0 mm
    with BuildPart() as bp:
        with Locations((xc_f, FENCE_INNER_Y + FENCE_THK / 2.0,
                        TABLE_TOP_Z + FENCE_H / 2.0)):
            Box(len_f, FENCE_THK, FENCE_H)
        for sx in (-1, 1):
            with Locations((xc_f + sx * (len_f / 2.0),
                            FENCE_INNER_Y + FENCE_THK / 2.0,
                            TABLE_TOP_Z + FENCE_H)):
                Box(4.0, FENCE_THK + 2.0, 4.0, rotation=(0, 45.0, 0),
                    mode=Mode.SUBTRACT)
        with Locations((X_DOVE_CENTER, boss_yc, X_SCREW_Z)):
            Box(20.0, boss_thk, 14.0)
        with Locations((TABLE_X_START + 2.0, FENCE_INNER_Y, TABLE_TOP_Z + 2.0)):
            Box(1.5, 1.2, 4.0, mode=Mode.SUBTRACT)
        # Full-length Ø6.4 mm +Y-peaked teardrop steel-rod bore (support-free on Rx(+90°))
        insert(make_teardrop_bore_x(
            TABLE_X_START, TABLE_X_END,
            STEEL_ROD_BORE_Y, STEEL_ROD_BORE_Z,
            STEEL_ROD_BORE_D / 2.0, apex_dir="+y",
        ), mode=Mode.SUBTRACT)
        dt_x_tongue = make_dovetail_xz_cut(
            xc=X_DOVE_CENTER,
            y_start=FENCE_INNER_Y,
            y_end=boss_y1,
            z_top=TABLE_TOP_Z,
            base_w=18.0,
            depth=5.0,
            clearance=CLR_DOVETAIL,
            trim_bottom=0.4,
        )
        insert(dt_x_tongue)
        # M6 clearance bore confined to rear boss (Y = 26.5..34.5, clear of steel-bar channel!)
        with Locations((X_DOVE_CENTER, 30.5, X_SCREW_Z)):
            Cylinder(radius=M6_CLEAR_D / 2.0, height=8.0, rotation=(90, 0, 0),
                     mode=Mode.SUBTRACT)
        # Captive M6 hex nut pocket open at +Y=34.0 (Y = 28.6..34.0 -> 2.6 mm wall to boss_y0)
        nut_x = make_hex_prism(M6_NUT_AF, M6_NUT_H).rotate(Axis.X, 90.0).translate(
            (X_DOVE_CENTER, boss_y1, X_SCREW_Z)
        )
        add(nut_x, mode=Mode.SUBTRACT)
    fence = bp.part
    fence.label = "12_carro_tope_lateral_x"
    fence.color = COL_ORANGE
    return fence


def build_clamp_bridge():
    """13_carro_puente_prensa: ergonomic arched cobalt-blue bow hold-down bridge."""
    z_clamp_bot = TABLE_TOP_Z + WOOD_H            # 79.5 mm
    bow_pts = [
        (-35.0, z_clamp_bot),
        (35.0, z_clamp_bot),
        (35.0, z_clamp_bot + 8.0),
        (24.0, z_clamp_bot + 8.5),
        (16.0, z_clamp_bot + 12.0),
        (-16.0, z_clamp_bot + 12.0),
        (-24.0, z_clamp_bot + 8.5),
        (-35.0, z_clamp_bot + 8.0),
    ]
    with BuildPart() as bp:
        with BuildSketch(Plane.YZ.offset(304.0)) as sk_b:
            with BuildLine():
                Polyline(*bow_pts, close=True)
            make_face()
        extrude(sk_b.sketch, amount=16.0)
        for sy in (-1, 1):
            with Locations((312.0, sy * 29.0, z_clamp_bot + 4.5)):
                Cylinder(radius=2.25, height=12.0, mode=Mode.SUBTRACT)
            with Locations((312.0, sy * 29.0, z_clamp_bot + 10.0)):
                Cylinder(radius=4.1, height=8.0, mode=Mode.SUBTRACT)
    clamp = bp.part
    clamp.label = "13_carro_puente_prensa"
    clamp.color = COL_BLUE
    return clamp


def build_handwheel(name: str) -> Solid:
    """15_volante_m6_graduado: Ø28 mm 5-lobe ergonomic Dremel-orange star knob + 10-tick dial."""
    r_out = 14.0
    h = 13.0
    with BuildPart() as bp:
        Cylinder(radius=r_out, height=9.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
        with Locations((0, 0, 9.0)):
            Cylinder(radius=12.0, height=4.0,
                     align=(Align.CENTER, Align.CENTER, Align.MIN))
        for k in range(5):
            ang = math.radians(k * 72.0)
            fx = 16.2 * math.cos(ang)
            fy = 16.2 * math.sin(ang)
            with Locations((fx, fy, 4.5)):
                Cylinder(radius=5.2, height=10.5, mode=Mode.SUBTRACT)
        # Shallow crisp radial tick notches (0.55 mm deep -> clean thick perimeter wall!)
        for k in range(10):
            ang = math.radians(k * 36.0)
            tx = 11.4 * math.cos(ang)
            ty = 11.4 * math.sin(ang)
            with Locations((tx, ty, h - 0.55)):
                Box(2.2, 1.0, 1.3, rotation=(0, 0, k * 36.0), mode=Mode.SUBTRACT)
        Cylinder(radius=M6_CLEAR_D / 2.0, height=h + 2.0,
                 align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        nut = make_hex_prism(M6_NUT_AF, M6_NUT_H).translate((0, 0, h - M6_NUT_H + 0.1))
        add(nut, mode=Mode.SUBTRACT)
    hw = bp.part
    hw.label = name
    hw.color = COL_ORANGE
    return hw


def build_vblock_accessory() -> Solid:
    """14_suplemento_bloque_v90: chamfered cobalt-blue 90° V-block cradle with grip grooves."""
    with BuildPart() as bp:
        with Locations((0, 0, 10.0)):
            Box(50.0, 48.0, 20.0)
        with BuildSketch(Plane.YZ.offset(-27.0)) as sk_v:
            Polygon((-18.0, 21.0), (18.0, 21.0), (0.0, 3.0), align=None)
        extrude(sk_v.sketch, amount=54.0, mode=Mode.SUBTRACT)
        for sy in (-1, 1):
            with Locations((0, sy * 24.0, 20.0)):
                Box(52.0, 3.0, 3.0, rotation=(45.0, 0, 0), mode=Mode.SUBTRACT)
            with Locations((0, sy * 23.6, 10.0)):
                Box(36.0, 1.8, 3.5, mode=Mode.SUBTRACT)
        for sy in (-1, 1):
            with Locations((0, sy * 22.0, -1.0)):
                Cylinder(radius=1.9, height=2.2)
    vb = bp.part
    vb.label = "14_suplemento_bloque_v90"
    vb.color = COL_BLUE
    return vb


def build_tolerance_coupon() -> Solid:
    """16_prueba_tolerancias_10min: Fast 55×35×12 mm PETG fit-check coupon."""
    with BuildPart() as bp:
        with Locations((0, 0, 6.0)):
            Box(55.0, 35.0, 12.0)
        with Locations((-15.0, 5.0, 6.0)):
            Cylinder(radius=RAIL_R + CLR_SLIP_RADIAL, height=14.0, mode=Mode.SUBTRACT)
        with Locations((2.0, 7.0, 12.0 - M4_6_PILOT_H / 2.0)):
            Cylinder(radius=M4_6_PILOT_D / 2.0, height=M4_6_PILOT_H + 0.2, mode=Mode.SUBTRACT)
        with Locations((14.0, 7.0, 12.0 - M3_6_PILOT_H / 2.0)):
            Cylinder(radius=M3_6_PILOT_D / 2.0, height=M3_6_PILOT_H + 0.2, mode=Mode.SUBTRACT)
        nut = make_hex_prism(M6_NUT_AF, M6_NUT_H).translate((14.0, -8.0, 12.0 - M6_NUT_H + 0.1))
        add(nut, mode=Mode.SUBTRACT)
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


def build_profile_fit_gauge() -> Solid:
    """17_galga_perfil_dremel_c1_c2: 6-minute dual flat gauge for C1 + C2 profiles."""
    pts_c2 = superellipse_points_2d(C2_BORE_W, C2_BORE_H, p=C2_BORE_P, n_pts=96)
    with BuildPart() as bp:
        with BuildSketch() as sk:
            RectangleRounded(104.0, 70.0, 10.0)
        extrude(sk.sketch, amount=4.0)
        with Locations((-28.0, 0.0, 2.0)):
            Cylinder(radius=C1_BORE_DIA / 2.0, height=6.0, mode=Mode.SUBTRACT)
        with Locations((-28.0, 24.0, 2.0)):
            Box(2.5, 28.0, 6.0, mode=Mode.SUBTRACT)
        with BuildSketch(Plane.XY.offset(-1.0)) as sk_se:
            with BuildLine():
                Polyline(*[(y + 18.0, z) for (y, z) in pts_c2], close=True)
            make_face()
        extrude(sk_se.sketch, amount=6.0, mode=Mode.SUBTRACT)
        with Locations((18.0, 29.0, 2.0)):
            Box(2.5, 16.0, 6.0, mode=Mode.SUBTRACT)
    gauge = bp.part
    gauge.label = "17_galga_perfil_dremel_c1_c2"
    gauge.color = COL_ORANGE
    return gauge


# ==============================================================================
# 4. HERRAJES Y REFERENCIAS (SOLO PARA ENSAMBLAJE Y VERIFICACION 3D)
# ==============================================================================

def build_reference_hardware():
    hw = []
    for idx, sy in enumerate((-1, 1), start=1):
        with BuildPart() as bp:
            with Locations((RAIL_LENGTH / 2.0, sy * RAIL_Y, Z_RAIL)):
                Cylinder(radius=RAIL_R, height=RAIL_LENGTH, rotation=(0, 90, 0))
        s = bp.part
        s.label = f"hw_varilla_10mm_{idx}"
        s.color = Color("#cbd5e1")
        hw.append(s)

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

    # Husillo roscado M6 Z (Z = 18..95 mm, libre arriba tras quitar brazo superior redundante)
    with BuildPart() as bp:
        with Locations((Z_SCREW_X, Z_SCREW_Y, 56.5)):
            Cylinder(radius=3.0, height=77.0)
    hz = bp.part
    hz.label = "hw_husillo_m6_z"
    hz.color = Color("#9ca3af")
    hw.append(hz)

    # Husillo roscado M6 X (Y = +27.5..+64.0 mm, libre del canal de varilla de acero)
    with BuildPart() as bp:
        with Locations((X_DOVE_CENTER, 45.75, X_SCREW_Z)):
            Cylinder(radius=3.0, height=36.5, rotation=(90, 0, 0))
    hx = bp.part
    hx.label = "hw_husillo_m6_x"
    hx.color = Color("#9ca3af")
    hw.append(hx)

    with BuildPart() as bp:
        with Locations((218.5, 0, Z_SPINDLE)):
            Cylinder(radius=1.5, height=133.0, rotation=(0, 90, 0))
    bit = bp.part
    bit.label = "ref_broca_din1869_3mm"
    bit.color = Color("#475569")
    hw.append(bit)

    with BuildPart() as bp:
        with Locations((365.0, 0, TABLE_TOP_Z + WOOD_H / 2.0)):
            Box(160.0, WOOD_W, WOOD_H)
    wood = bp.part
    wood.label = "ref_liston_15x30"
    wood.color = Color("#d9a066")
    hw.append(wood)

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
        add_bolt(f"hw_m4_c1_{idx}", (C1_X_CENTER, sy * C1_BOLT_Y, 73.5), 80.5, 14.0)
        add_bolt(f"hw_m4_c2_cap_{idx}", (C2_X_CENTER, sy * C2_BOLT_Y, 76.5), 85.0, 17.0)
        add_bolt(f"hw_m4_c2_cal_{idx}", (C2_X_CENTER, sy * C2_BOLT_Y, 39.0), 44.0, 10.0)
        add_bolt(f"hw_m4_prensa_{idx}", (312.0, sy * 29.0, 74.5), 85.5, 22.0)

    return hw


# ==============================================================================
# 5. ENSAMBLAJE Y ORIENTACIONES DE IMPRESION (EXPORTACION STL DESACTIVADA)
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

hw_z_wheel = build_handwheel("15a_volante_m6_z").translate((Z_SCREW_X, Z_SCREW_Y, 82.0))
hw_x_wheel = build_handwheel("15b_volante_m6_x").rotate(Axis.X, -90.0).translate(
    (X_DOVE_CENTER, 44.0, X_SCREW_Z)
)

vblock_acc = build_vblock_accessory()
tol_coupon = build_tolerance_coupon()
profile_gauge = build_profile_fit_gauge()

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

# Optimal support-free flat print orientations (shared with read-only audit & future export)
# Note: (0, -90, 0) puts the -X face flat on bed Z=0 (normal pointing -Z)
PRINT_SPECS = [
    ("01_cabezal_delantero_base", c1_base, (0, -90, 0)),
    ("02_cabezal_delantero_tapa", c1_cap, (0, -90, 0)),
    ("03_cabezal_trasero_base", c2_base, (0, -90, 0)),
    ("04_cabezal_trasero_cuna_ajustable", c2_cradle, (0, -90, 0)),
    ("05_cabezal_trasero_tapa", c2_cap, (0, -90, 0)),
    ("06_bloque_trasero_varillas", rear_block, (0, -90, 0)),
    ("07_tope_profundidad", depth_stop, (0, -90, 0)),
    ("08_puente_guia_broca", guide_body, (0, -90, 0)),
    ("09_puente_guia_tapa_623zz", guide_cap, (0, -90, 0)),
    ("10_carro_base_lm10uu", carriage_base, (0, 0, 0)),
    ("11_carro_mesa_elevadora_z", z_table, (0, 0, 0)),
    ("12_carro_tope_lateral_x", x_fence, (90, 0, 0)),
    ("13_carro_puente_prensa", clamp_bridge, (0, 0, 0)),
    ("14_suplemento_bloque_v90", vblock_acc, (0, 90, 0)),
    ("15_volante_m6_graduado", build_handwheel("15_volante_m6_graduado"), (0, 0, 0)),
    ("16_prueba_tolerancias_10min", tol_coupon, (0, 0, 0)),
    ("17_galga_perfil_dremel_c1_c2", profile_gauge, (0, 0, 0)),
]

reference_hw = build_reference_hardware()

# Export all 17 flat-oriented STLs for Bambu Lab A1 (set GEMCAD_EXPORT_STLS=0 to skip)
stl_dir = Path(__file__).resolve().parent.parent / "exports" / "stl_bambu_a1"
if os.environ.get("GEMCAD_EXPORT_STLS", "1") == "1":
    stl_dir.mkdir(parents=True, exist_ok=True)
    for stem, solid, rot_xyz in PRINT_SPECS:
        oriented = solid.rotate(Axis.X, rot_xyz[0]).rotate(Axis.Y, rot_xyz[1]).rotate(Axis.Z, rot_xyz[2])
        bb = oriented.bounding_box()
        centered = oriented.translate((
            -0.5 * (bb.min.X + bb.max.X),
            -0.5 * (bb.min.Y + bb.max.Y),
            -bb.min.Z,
        ))
        export_stl(centered, str(stl_dir / f"{stem}.stl"))

result = Compound(children=printable_parts + reference_hw, label="dremel_4250_assembly")
