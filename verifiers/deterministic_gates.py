from dataclasses import dataclass
from typing import Dict, List, Tuple

AUTHORITY_RANK: Dict[str, int] = {
    "Preliminary": 10,
    "Permit": 20,
    "Bid": 30,
    "IFC": 40,
    "Field_Directive": 50,
    "RFI_Response": 60,
    "Addendum": 70,
    "AHJ_Letter": 80,
}

@dataclass(frozen=True)
class DocumentClaim:
    parameter: str
    value: float
    unit: str
    doc_type: str
    revision_date: str
    source_file: str

def resolve_governing_claim(claims: List[DocumentClaim]) -> DocumentClaim:
    if not claims:
        raise ValueError("No claims supplied")
    return max(claims, key=lambda c: (AUTHORITY_RANK.get(c.doc_type, 0), c.revision_date))

def verify_aisc360_flexure(moment_knm: float, zx_cm3: float, fy_mpa: float, phi: float = 0.90) -> Tuple[bool, float]:
    phi_mn_knm = phi * (fy_mpa * zx_cm3) / 1000.0
    dcr = moment_knm / max(phi_mn_knm, 1e-9)
    return dcr <= 1.0, round(dcr, 4)

def verify_nec2023_voltage_drop(current_a: float, length_m: float, r_ohm_per_km: float, voltage_v: float, three_phase: bool = True) -> Tuple[bool, float]:
    factor = 1.7320508 if three_phase else 2.0
    v_drop = factor * current_a * (length_m / 1000.0) * r_ohm_per_km
    pct = 100.0 * v_drop / max(voltage_v, 1e-9)
    return pct <= 3.0, round(pct, 4)

def verify_ashrae901_chiller_cop(cooling_kw: float, input_kw: float, min_cop: float = 5.5) -> Tuple[bool, float]:
    cop = cooling_kw / max(input_kw, 1e-9)
    return cop >= min_cop, round(cop, 4)

def verify_civil_bearing_capacity(load_kn: float, area_m2: float, q_allow_kpa: float) -> Tuple[bool, float]:
    q_applied = load_kn / max(area_m2, 1e-9)
    ratio = q_applied / max(q_allow_kpa, 1e-9)
    return ratio <= 1.0, round(ratio, 4)
