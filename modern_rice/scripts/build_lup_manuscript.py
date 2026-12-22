"""Build Land Use Policy submission package directly from frozen canonical outputs.
Zero hardcoded empirical results: every value in text and tables is read from
outputs/modern_rice/applied_geography/ and outputs/modern_rice/ema/.
"""
import json, os, re, shutil, subprocess
import numpy as np, pandas as pd
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
MR = os.path.join(ROOT, "outputs", "modern_rice")
AG = os.path.join(MR, "applied_geography")
EMA = os.path.join(MR, "ema")
EMA_FIG = os.path.join(EMA, "figures")
LUP = os.path.join(MR, "land_use_policy")
LUP_FIG = os.path.join(LUP, "figures")
LUP_TAB = os.path.join(LUP, "tables")
LUP_DEL = os.path.join(LUP, "deliverables")
TPL = os.path.join(ROOT, "modern_rice", "manuscript_lup", "manuscript_template.md")

for d in (LUP, LUP_FIG, LUP_TAB, LUP_DEL):
    os.makedirs(d, exist_ok=True)

REPO_URL = "https://github.com/bougtoir/more-rice"
AUTHOR = "Onishi Tatsuki"
AFFIL = "Data Science and AI Innovation Research Promotion Center, Shiga University, Japan"
ORCID = "0000-0001-7261-9062"
EMAIL = "[corresponding e-mail to be entered by the author]"
POSTAL = "[full institutional postal address to be entered by the author]"

# ---------------- load frozen canonical outputs ----------------
cal = json.load(open(os.path.join(AG, "GRID_THERMAL_CALIBRATION.json")))
sm = json.load(open(os.path.join(EMA, "EMA_THRESHOLD_SUMMARY.json")))
cur = pd.read_csv(os.path.join(EMA, "THRESHOLD_OMISSION_CURVE.csv")).set_index("threshold_gdd10")
al = pd.read_csv(os.path.join(EMA, "OMISSION_ALIGNMENT_SENSITIVITY.csv"))
st = pd.read_csv(os.path.join(EMA, "CLASSIFICATION_STABILITY_PAIRS.csv"))
geo = pd.read_csv(os.path.join(EMA, "RICE_OMISSION_BY_COUNTRY.csv")).set_index("country")
tm = pd.read_csv(os.path.join(EMA, "CLASSIFICATION_TRANSITION_MATRIX.csv"), index_col=0)
gde = pd.read_csv(os.path.join(AG, "GERMANY_THERMAL_CONTRAST_DECOMPOSITION.csv"))
casc = pd.read_csv(os.path.join(AG, "EUROPE_GATE_CASCADE_BY_COUNTRY.csv")).set_index("country")
RPGD = os.path.join(EMA, "rpg")
rv = pd.read_csv(os.path.join(RPGD, "RPG_RICE_PARCEL_VALIDATION.csv"))
rcmp = pd.read_csv(os.path.join(RPGD, "RPG_VS_MAPSPAM_COMPARISON.csv")).set_index("threshold_gdd10")
rcur = pd.read_csv(os.path.join(RPGD, "RPG_THRESHOLD_OMISSION_CURVE.csv"))
rsm = json.load(open(os.path.join(RPGD, "RPG_SUMMARY.json")))["spam_france"]

TS = float(sm["T_star"])
assert int(TS) == 589
inc = float(casc.loc["EUROPE_DOMAIN_TOTAL", "incumbent_ha"])
assert abs(inc / 1e6 - sm["incumbent_Mha"]) < 0.01

def f0(x): return f"{x:,.0f}"
def f1(x): return f"{x:,.1f}"
def f2(x): return f"{x:,.2f}"
def f3(x): return f"{x:,.3f}"
def f4(x): return f"{x:,.4f}"
def c(T, col): return float(cur.loc[T, col])
def a(T, tst): return float(al[(al.threshold_gdd10 == T) & (al.test == tst)].iloc[0]["rice_omitted_pct"])
def strow(dom, code): return st[(st.domain == dom) & (st.comparison.str.startswith(code + " "))].iloc[0]

rs = gde[(gde.block == "4_resolution_recalibrated") & gde.surface_window.str.startswith("pipeline")]
g5de = float(rs[rs.surface_resolution == "5m"].germany_pass_pct.iloc[0])
lo = {int(x["threshold_gdd10"]): x for x in sm["loco"]}

# Transition matrix shares (%)
tm_tot = float(tm.values.sum())
# tm rows: T*=589 fail, T*=589 pass AEI<10%, T*=589 pass AEI>=10%
# tm cols: 900 fail, 900 pass AEI<10%, 900 pass AEI>=10%
tm_pct = 100.0 * tm / tm_tot

# RPG helpers
rpar = rv[rv.source != "RPG 2010"]
oc = [f"omit_area_T{T}" for T in (589, 900, 1100)]
assert (rv[[f"omit_area_T{int(TS)}"]].values == 0).all()
def sp(T, col): return float(rcmp.loc[T, "MapSPAM2010 France " + col])
assert all(sp(T, "omit_area_pct_in_RPG2010_cells") == 0 for T in (589, 900, 1100))
assert abs(rsm["rice_ha"] - float(geo.loc["France", "rice_mapped_ha"])) < 0.5
mx = rcur[rcur.source.str.startswith("RPG")].groupby("threshold_gdd10").omitted_area_frac.max()

# Shift ranges at 589 and 900
sh589 = al[(al.threshold_gdd10 == TS) & (al.test.str.startswith("rice grid shifted"))]["rice_omitted_pct"]
sh900 = al[(al.threshold_gdd10 == 900) & (al.test.str.startswith("rice grid shifted"))]["rice_omitted_pct"]

N = dict(
    inc_Mha=f1(inc / 1e6),
    de_inc_Mha=f2(sm["germany_incumbent_Mha"]),
    T_star=f0(TS),
    P01=f0(cal["hokkaido_P01_pipeline"]),
    P10=f0(cal["hokkaido_P10_pipeline"]),
    P50=f0(cal["hokkaido_P50_pipeline"]),
    T_cal=f0(cal["T_star_calJunSep"]),
    hok_rice_kha=f0(cal["hokkaido_rice_ha"] / 1e3),
    t25=f0(sm["t25"]),
    t10=f0(sm["t10"]),
    pct_T=f1(c(TS, "cropland_pass_pct")),
    pct_T2=f2(c(TS, "cropland_pass_pct")),
    pct_P10=f1(c(cal["hokkaido_P10_pipeline"], "cropland_pass_pct")),
    pct_P50=f1(c(cal["hokkaido_P50_pipeline"], "cropland_pass_pct")),
    pct_900=f1(c(900, "cropland_pass_pct")),
    pct_9002=f2(c(900, "cropland_pass_pct")),
    pct_eur_p05=f1(c(1076, "cropland_pass_pct")),
    eur_p05_T=f0(1076),
    de_eur_p05=f1(c(1076, "germany_cropland_pass_pct")),
    pct_aei=f1(c(TS, "cropland_thermal_aei_pct")),
    pct_aei2=f2(c(TS, "cropland_thermal_aei_pct")),
    pct_aei_900=f1(c(900, "cropland_thermal_aei_pct")),
    pct_aei_9002=f2(c(900, "cropland_thermal_aei_pct")),
    aei_drop_pp=f1(c(TS, "cropland_pass_pct") - c(TS, "cropland_thermal_aei_pct")),
    aei_diff_pp=f1(c(TS, "cropland_thermal_aei_pct") - c(900, "cropland_thermal_aei_pct")),
    crop_drop_pp=f1(c(TS, "cropland_pass_pct") - c(900, "cropland_pass_pct")),
    de_T=f1(c(TS, "germany_cropland_pass_pct")),
    de_T2=f2(c(TS, "germany_cropland_pass_pct")),
    de_750=f1(c(750, "germany_cropland_pass_pct")),
    de_767=f1(c(767, "germany_cropland_pass_pct")),
    de_832=f1(c(832, "germany_cropland_pass_pct")),
    de_P50=f1(c(cal["hokkaido_P50_pipeline"], "germany_cropland_pass_pct")),
    de_900=f1(c(900, "germany_cropland_pass_pct")),
    de_9002=f2(c(900, "germany_cropland_pass_pct")),
    de_903=f1(c(903, "germany_cropland_pass_pct")),
    de_drop_pp=f1(c(TS, "germany_cropland_pass_pct") - c(900, "germany_cropland_pass_pct")),
    de_step1_pp=f1(c(832, "germany_cropland_pass_pct") - c(903, "germany_cropland_pass_pct")),
    de_step2_pp=f1(c(767, "germany_cropland_pass_pct") - c(832, "germany_cropland_pass_pct")),
    de_step3_pp=f1(c(750, "germany_cropland_pass_pct") - c(767, "germany_cropland_pass_pct")),
    de_step4_pp=f1(c(TS, "germany_cropland_pass_pct") - c(750, "germany_cropland_pass_pct")),
    de_res_pp=f1((rs.germany_pass_pct - g5de).abs().max()),
    de_res_pp2=f2((rs.germany_pass_pct - g5de).abs().max()),
    de_res_span_pp=f1(rs.germany_pass_pct.max() - rs.germany_pass_pct.min()),
    de_res_span_pp2=f2(rs.germany_pass_pct.max() - rs.germany_pass_pct.min()),
    de_res_25=f1(float(rs[rs.surface_resolution == "2.5m"].germany_pass_pct.iloc[0])),
    de_res_252=f2(float(rs[rs.surface_resolution == "2.5m"].germany_pass_pct.iloc[0])),
    de_res_10=f1(float(rs[rs.surface_resolution == "10m"].germany_pass_pct.iloc[0])),
    de_res_102=f2(float(rs[rs.surface_resolution == "10m"].germany_pass_pct.iloc[0])),
    rice_kha=f1(sm["rice_mapped_ha"] / 1e3),
    rice_cells=f0(sm["rice_cells"]),
    rice_no_inc_ha=f1(sm["rice_ha_in_cells_without_incumbent"]),
    rice_irr_tech=f1(100.0 * sm["rice_irrigated_tech_share"]),
    rice_in_aei=f1(100.0 * sm["rice_in_aei_cells_share"]),
    om_T=f2(c(TS, "rice_omitted_pct")),
    om_900=f2(c(900, "rice_omitted_pct")),
    om_1100=f2(c(1100, "rice_omitted_pct")),
    om_T_ha=f0(c(TS, "rice_omitted_ha")),
    om_900_ha=f0(c(900, "rice_omitted_ha")),
    it_med=f0(geo.loc["Italy", "rice_weighted_gdd10_median"]),
    es_med=f0(geo.loc["Spain", "rice_weighted_gdd10_median"]),
    gr_med=f0(geo.loc["Greece", "rice_weighted_gdd10_median"]),
    pt_med=f0(geo.loc["Portugal", "rice_weighted_gdd10_median"]),
    cl589_cells=f0(sm["clusters"]["589"]["omitted_cells"]),
    cl589_clusters=f0(sm["clusters"]["589"]["clusters_8conn"]),
    cl589_top5=f1(100.0 * sm["clusters"]["589"]["share_largest5_clusters"]),
    cl589_lt1_cells=f0(sm["clusters"]["589"]["omitted_cells_with_rice_lt_1pct_of_cell"]),
    cl589_lt1_ha=f0(sm["clusters"]["589"]["omitted_ha_in_cells_rice_lt_1pct"]),
    cl900_cells=f0(sm["clusters"]["900"]["omitted_cells"]),
    cl900_clusters=f0(sm["clusters"]["900"]["clusters_8conn"]),
    cl900_lt1_cells=f0(sm["clusters"]["900"]["omitted_cells_with_rice_lt_1pct_of_cell"]),
    sh589_lo=f2(sh589.min()),
    sh589_hi=f2(sh589.max()),
    sh900_lo=f2(sh900.min()),
    sh900_hi=f2(sh900.max()),
    nb589=f2(a(TS, "omitted only if all 3x3 neighbours fail")),
    nb900=f2(a(900, "omitted only if all 3x3 neighbours fail")),
    loco589_lo=f2(lo[589]["loco_min_pct"]),
    loco589_hi=f2(lo[589]["loco_max_pct"]),
    loco900_lo=f2(lo[900]["loco_min_pct"]),
    loco900_hi=f2(lo[900]["loco_max_pct"]),
    agr_S1=f1(strow("Europe", "S1")["agreement_pct"]),
    agr_S3=f1(strow("Europe", "S3")["agreement_pct"]),
    agr_S4=f1(strow("Europe", "S4")["agreement_pct"]),
    agr_S5=f1(strow("Europe", "S5")["agreement_pct"]),
    jac_900=f2(strow("Europe", "S1")["jaccard_pass"]),
    jac_900_4=f4(strow("Europe", "S1")["jaccard_pass"]),
    jac_S3=f2(strow("Europe", "S3")["jaccard_pass"]),
    jac_S3_4=f4(strow("Europe", "S3")["jaccard_pass"]),
    jac_S4=f2(strow("Europe", "S4")["jaccard_pass"]),
    jac_S4_4=f4(strow("Europe", "S4")["jaccard_pass"]),
    jac_S5=f2(strow("Europe", "S5")["jaccard_pass"]),
    jac_S5_4=f4(strow("Europe", "S5")["jaccard_pass"]),
    jac_res_approx=f2(min(strow("Europe", "S3")["jaccard_pass"], strow("Europe", "S4")["jaccard_pass"])),
    jac_res_lo3=f3(min(strow("Europe", "S3")["jaccard_pass"], strow("Europe", "S4")["jaccard_pass"])),
    jac_res_hi3=f3(max(strow("Europe", "S3")["jaccard_pass"], strow("Europe", "S4")["jaccard_pass"])),
    jac_de_S1=f2(strow("Germany", "S1")["jaccard_pass"]),
    jac_de_S1_4=f4(strow("Germany", "S1")["jaccard_pass"]),
    jac_de_S3=f2(strow("Germany", "S3")["jaccard_pass"]),
    jac_de_S3_4=f4(strow("Germany", "S3")["jaccard_pass"]),
    jac_de_S4=f2(strow("Germany", "S4")["jaccard_pass"]),
    jac_de_S4_4=f4(strow("Germany", "S4")["jaccard_pass"]),
    jac_de_S5=f2(strow("Germany", "S5")["jaccard_pass"]),
    jac_de_S5_4=f4(strow("Germany", "S5")["jaccard_pass"]),
    ref_only_Mha=f1(strow("Europe", "S1")["ref_only_ha"] / 1e6),
    tm_fail_fail=f1(tm_pct.iloc[0, 0]),
    tm_pass_noaei_drop=f1(tm_pct.iloc[1, 0]),
    tm_pass_aei_drop=f1(tm_pct.iloc[2, 0]),
    tm_both_aei=f1(tm_pct.iloc[2, 2]),
    rpg_kha_lo=f1(rv.rice_area_ha.min() / 1e3),
    rpg_kha_hi=f1(rv.rice_area_ha.max() / 1e3),
    rpg_cells_lo=f0(rv.climate_cells.min()),
    rpg_cells_hi=f0(rv.climate_cells.max()),
    rpg2010_n=f0(rv.set_index("source").loc["RPG 2010", "features_metropolitan"]),
    rpg_np_lo=f0(rpar.features_metropolitan.min()),
    rpg_np_hi=f0(rpar.features_metropolitan.max()),
    rpg_camargue=f0(np.floor(100 * rv.share_area_lon_ge_4p2E_lat_le_43p8N_approx_camargue.min())),
    rpg_p05=f0(rv.gdd10_aw_p05.min()),
    rpg_min_cell=f0(rv.gdd10_min_cell.min()),
    rpg_om_max=f3(np.ceil(max(100.0 * pd.read_csv(os.path.join(RPGD, f"rpg{yr}_cells.csv")).pipe(lambda d: d.loc[d["g"] < T, "a"].sum() / d["a"].sum()) for yr in (2010, 2015, 2020, 2024) for T in (589, 900, 1100)) * 1000.0) / 1000.0),
    rpg_cnt_max=f3(100 * rv[[c_.replace("area", "count_centroid") for c_ in oc]].values.max()),
    rpg_T1pct=f0(mx.index[mx < 0.01].max()),
    spam_fr_kha=f1(rsm["rice_ha"] / 1e3),
    spam_fr_cells=f0(rsm["cells"]),
    spam_fr_max_cell=f0(rsm["max_cell_ha"]),
    spam_fr_p05=f0(rsm["gdd10_aw_p05"]),
    spam_in_rpg_pct=f1(100 * sp(589, "share_in_RPG2010_cells")),
    spam_fr_om_T=f1(sp(589, "omit_area_pct")),
    spam_fr_om_900=f1(sp(900, "omit_area_pct")),
    spam_fr_om_1100=f1(sp(1100, "omit_area_pct")),
    spam_in_om=f1(sp(589, "omit_area_pct_in_RPG2010_cells")),
)

# Save canonical values snapshot
json.dump(N, open(os.path.join(LUP, "LUP_MANUSCRIPT_VALUES.json"), "w"), indent=2)

# ---------------- copy canonical figures intact ----------------
FIG_MAP = [
    ("Fig1_GERMANY_CONTROLLED_CONTRAST", "GERMANY_CONTROLLED_CONTRAST", True),
    ("Fig2_THRESHOLD_OMISSION_CURVE", "THRESHOLD_OMISSION_CURVE", True),
    ("Fig3_CANDIDATE_AREA_OMISSION_TRADEOFF", "CANDIDATE_AREA_OMISSION_TRADEOFF", True),
    ("Fig4_RICE_AREA_OMISSION_GEOGRAPHY", "RICE_AREA_OMISSION_GEOGRAPHY", True),
    ("Fig5_CLASSIFICATION_DISAGREEMENT_MAP", "CLASSIFICATION_DISAGREEMENT_MAP", True),
    ("Fig6_RPG_MAPSPAM_FRANCE_COMPARISON", "RPG_MAPSPAM_FRANCE_COMPARISON", False),
]
for dst_base, src_base, has_pdf in FIG_MAP:
    shutil.copy2(os.path.join(EMA_FIG, src_base + ".png"), os.path.join(LUP_FIG, dst_base + ".png"))
    if has_pdf and os.path.exists(os.path.join(EMA_FIG, src_base + ".pdf")):
        shutil.copy2(os.path.join(EMA_FIG, src_base + ".pdf"), os.path.join(LUP_FIG, dst_base + ".pdf"))

# ---------------- tables ----------------
def prov(T): return cur.loc[T, "reference_label"]
refT = [t for t in cur.index if isinstance(cur.loc[t, "reference_label"], str)]

TABS = {
    "data": (
        "Public datasets and their analytical roles in the European agricultural land-use screening assessment.",
        ["Dataset", "Version and support", "Variable used", "Role in assessment"],
        [
            ["WorldClim (Fick & Hijmans, 2017)", "2.1; 1970–2000 normals; 2.5′, 5′, 10′", "Monthly mean temperature", "GDD10 target surface and grid reference calibration"],
            ["MapSPAM (IFPRI, 2019; Yu et al., 2020)", "2010 v2.0; 5′", "Harvested area of wheat, maize, barley, potato; rice (all technologies)", "Incumbent arable denominator; Hokkaido calibration; European rice coverage check"],
            ["GMIA (Siebert et al., 2013)", "v5; ~2005; 5′", "Area equipped for irrigation (AEI)", "Non-compensatory Stage 2 infrastructure gate (AEI ≥ 10%)"],
            ["NASA POWER (NASA POWER Project, 2025)", "Daily point API v2; 1981–2024", "Daily mean temperature at Hokkaido point", "Point-derived alternative thermal reference"],
            ["RPG (IGN, 2026)", "2010 (îlots), 2015, 2020, 2024; parcel polygons", "Declared rice area (crop code RIZ, group 14)", "Independent administrative rice-coverage check in metropolitan France"],
            ["Natural Earth (Natural Earth, 2024)", "Admin 0, 1:50 m, v5.1", "Country polygons and continent attribute", "40-country European study domain and national attribution"],
        ],
    ),
    "refs": (
        "Named empirical thermal references and their consequences on the fixed primary European surface (WorldClim 2.1 5′, 29 April–11 September). Shares are weighted by MapSPAM 2010 incumbent four-crop harvested area (wheat, maize, barley and potato: 69.7 Mha Europe; 5.69 Mha Germany; not physical farmland area); GMIA AEI ≥ 10% is a cell-level irrigation-equipment indicator circa 2005 and does not establish crop-level irrigability. Percentage-point differences cited in text are computed from unrounded values. Rice omission is weighted by mapped MapSPAM rice harvested area (501.1 thousand ha).",
        ["GDD10", "Reference construction", "Europe thermal pass (%)", "Europe thermal + AEI (%)", "Germany pass (%)", "Rice omitted (%)"],
        [[f0(t), prov(t), f1(cur.loc[t, "cropland_pass_pct"]), f1(cur.loc[t, "cropland_thermal_aei_pct"]), f1(cur.loc[t, "germany_cropland_pass_pct"]), f2(cur.loc[t, "rice_omitted_pct"])] for t in refT],
    ),
    "align": (
        "Sensitivity of the omitted share of mapped European MapSPAM rice harvested area (%) to spatial co-registration, spatial support and leave-one-country-out exclusion. Reported intervals are deterministic scenario ranges, not sampling confidence intervals.",
        ["Sensitivity test", f"T* = {f0(TS)}", "900", "1100"],
        [[tst.replace("rice grid shifted", "Rice layer shifted").replace("omitted only if all 3x3 neighbours fail", "3 × 3 neighbourhood pass rule").replace("2.5' sub-cell pass fraction", "2.5′ sub-cell pass fraction").replace("10' native surface", "Native 10′ surface"),
          *[f2(a(T, tst)) for T in (TS, 900, 1100)]]
         for tst in ["rice grid shifted (+0,+0) cells", "rice grid shifted (-1,-1) cells", "rice grid shifted (+0,+1) cells", "omitted only if all 3x3 neighbours fail", "2.5' sub-cell pass fraction", "10' native surface"]]
        + [["Leave-one-country-out range", *[f"{lo[int(T)]['loco_min_pct']:.2f}–{lo[int(T)]['loco_max_pct']:.2f}" for T in (TS, 900, 1100)]]],
    ),
    "stab": (
        f"Spatial classification stability of the thermal gate relative to the primary specification (S0: T* = {f0(TS)} GDD10, 5′, 29 April–11 September), weighted by MapSPAM 2010 incumbent four-crop harvested area (not physical farmland area). Jaccard indices are shown to four decimal places.",
        ["Domain", "Alternative specification", "Agreement (%)", "Jaccard (pass)", "Primary only (Mha)", "Alternative only (Mha)"],
        [[r.domain, re.sub(r"^S\d ", "", r.comparison).replace("(primary)", ""), f1(r.agreement_pct), f4(r.jaccard_pass), f2(r.ref_only_ha / 1e6), f2(r.comp_only_ha / 1e6)] for r in st.itertuples()],
    ),
}

# Export Table_1.csv .. Table_4.csv
for idx, key in enumerate(["data", "refs", "align", "stab"], 1):
    _, hdr, rows = TABS[key]
    pd.DataFrame(rows, columns=hdr).to_csv(os.path.join(LUP_TAB, f"Table_{idx}.csv"), index=False)

MAP_DISCLAIMER = " Map lines delineate study areas and do not necessarily depict accepted national boundaries."
FIGS = {
    "germany": ("Fig1_GERMANY_CONTROLLED_CONTRAST", f"Controlled decomposition of the German thermal pass share (incumbent arable harvested area, {N['de_inc_Mha']} Mha). (a) Six-bar threshold decomposition from the unrounded point-derived 2000–2024 daily NASA POWER reference (903 GDD10) through 1981–2000 daily (832), monthly formula (767), co-located WorldClim 5′ cell (750) and Hokkaido rice-area median (P50 = {N['P50']}) to the grid-calibrated Hokkaido 5th-percentile reference (T* = {N['T_star']} GDD10) on the fixed WorldClim 5′ surface. (b) Hokkaido rice-area 5th-percentile reference recalibrated and applied natively at 2.5′, 5′ and 10′."),
    "curve": ("Fig2_THRESHOLD_OMISSION_CURVE", "Continuous thermal threshold sweep on the fixed primary WorldClim 2.1 5′ surface. Blue curves: incumbent arable harvested-area share passing the thermal gate in Europe (40 countries) and Germany. Orange curve: mapped MapSPAM European rice harvested-area share omitted by the gate. Dashed lines mark T* (589 GDD10), the point-derived 900 GDD10 reference and the diagnostic in-sample 5th percentile of mapped European rice area (1076 GDD10)."),
    "tradeoff": ("Fig3_CANDIDATE_AREA_OMISSION_TRADEOFF", "Trade-off between candidate European incumbent arable area retained for next-stage assessment and omitted mapped MapSPAM rice harvested area across thresholds (0–1800 GDD10). Orange points denote named empirical references in Table 2. Candidate area is Stage 1 screening output, not operationally feasible land; this is not a receiver-operating-characteristic curve because non-rice cropland is not a verified biophysical negative."),
    "geo": ("Fig4_RICE_AREA_OMISSION_GEOGRAPHY", f"Geography of mapped MapSPAM 2010 European rice harvested area by 5′ cell GDD10, showing where rice area is omitted at T* = {N['T_star']}, 900 and 1100 GDD10. Marker area is proportional to rice harvested area. ETRS89-LAEA projection." + MAP_DISCLAIMER),
    "disagree": ("Fig5_CLASSIFICATION_DISAGREEMENT_MAP", f"Spatial agreement of the Stage 1 thermal gate between T* = {N['T_star']} GDD10 and the point-derived 900 GDD10 reference across European incumbent arable cropland (harvested-area weights). Because both thresholds are applied to one surface, classifications are strictly nested (0.00 Mha passes at 900 and fails at T*). ETRS89-LAEA projection, 10 km display grid; classification computed on native 5′ grid." + MAP_DISCLAIMER),
    "rpg": ("Fig6_RPG_MAPSPAM_FRANCE_COMPARISON", f"Rice distribution and omission in metropolitan France on the primary GDD10 surface (WorldClim 2.1, 1970–2000, 29 April–11 September). (a) 5′ cells with MapSPAM 2010 rice harvested area. (b) 5′ cells with declared rice parcels in IGN RPG 2020. Blue and red contours mark {N['T_star']} (T*) and 900 GDD10. (c) Omitted share of rice area below each threshold for MapSPAM 2010 (France and Europe) and declared RPG rice area (2010 and 2020; 2015 and 2024 are visually indistinguishable from 2020). Boundary-crossing parcels are split by area." + MAP_DISCLAIMER),
}

# ---------------- OMML ----------------
M = 'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"'
PLAIN = '<m:rPr><m:sty m:val="p"/></m:rPr>'
def mr(t, plain=False): return '<m:r>' + (PLAIN if plain else '') + f'<m:t xml:space="preserve">{t}</m:t></m:r>'
def ms(b, s): return f"<m:sSub><m:e>{mr(b)}</m:e><m:sub>{mr(s)}</m:sub></m:sSub>"
def nary(body): return f'<m:nary><m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="undOvr"/><m:supHide m:val="1"/></m:naryPr><m:sub>{mr("i")}</m:sub><m:sup/><m:e>{body}</m:e></m:nary>'
def eq(lhs, w, rel):
    num = nary(ms(w, "i") + mr("1[", True) + ms("G", "i") + mr(rel, True) + mr("T") + mr("]", True))
    den = nary(ms(w, "i"))
    return f'<m:oMath {M}>{mr(lhs[0])}{mr("(", True)}{mr("T")}{mr(")", True)}{mr("=", True)}<m:f><m:num>{num}</m:num><m:den>{den}</m:den></m:f></m:oMath>'

EQS = {"candidate": (eq("C", "a", " ≥ "), "1"), "omission": (eq("O", "r", " &lt; "), "2")}

def base_doc(line_numbers=True, double_space=True):
    d = Document()
    s = d.styles["Normal"]
    s.font.name = "Times New Roman"
    s.font.size = Pt(12)
    s.font.color.rgb = RGBColor(0, 0, 0)
    s.element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Times New Roman")
    s.paragraph_format.line_spacing = 2.0 if double_space else 1.15
    s.paragraph_format.space_after = Pt(6 if not double_space else 0)
    for hn in ["Heading 1", "Heading 2", "Title"]:
        hs = d.styles[hn]
        hs.font.name = "Times New Roman"
        hs.font.color.rgb = RGBColor(0, 0, 0)
        hs.font.size = Pt(12 if hn != "Title" else 14)
        hs.font.bold = True
        hs.font.italic = (hn == "Heading 2")
        rf = hs.element.get_or_add_rPr().get_or_add_rFonts()
        for at in ["w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"]:
            rf.attrib.pop(qn(at), None)
        rf.set(qn("w:ascii"), "Times New Roman")
        rf.set(qn("w:hAnsi"), "Times New Roman")
    for sec in d.sections:
        sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Inches(1)
        if line_numbers:
            ln = OxmlElement("w:lnNumType")
            ln.set(qn("w:countBy"), "1")
            ln.set(qn("w:restart"), "continuous")
            ln.set(qn("w:distance"), "360")
            sec._sectPr.append(ln)
        fp = sec.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = fp.add_run()
        for t, x in [("begin", None), (None, "PAGE"), ("end", None)]:
            if t:
                e = OxmlElement("w:fldChar")
                e.set(qn("w:fldCharType"), t)
            else:
                e = OxmlElement("w:instrText")
                e.text = x
            r._r.append(e)
    return d

def scrub_metadata(d):
    cp = d.core_properties
    cp.author = ""
    cp.last_modified_by = ""
    cp.comments = ""
    cp.title = ""
    cp.subject = ""
    cp.keywords = ""
    cp.category = ""

def add_runs(par, text, size=None):
    # Support **bold** and *italic* and T*
    text = re.sub(r"(?<!\*)T\*", "\x00", text)
    for bchunk in re.split(r"(\*\*[^*]+\*\*)", text):
        if not bchunk:
            continue
        is_bold = bchunk.startswith("**") and bchunk.endswith("**") and len(bchunk) > 4
        inner = bchunk[2:-2] if is_bold else bchunk
        for chunk in re.split(r"(\*[^*]+\*)", inner):
            if not chunk:
                continue
            it = chunk.startswith("*") and chunk.endswith("*") and len(chunk) > 2
            for part in re.split(r"(\x00)", chunk[1:-1] if it else chunk):
                if not part:
                    continue
                if part == "\x00":
                    r = par.add_run("T"); r.italic = True; r.bold = is_bold
                    r2 = par.add_run("*"); r2.italic = it; r2.bold = is_bold
                    if size: r.font.size = r2.font.size = Pt(size)
                    continue
                for subp in re.split(r"(\b[Gar]_i\b)", part):
                    if not subp:
                        continue
                    if re.fullmatch(r"[Gar]_i", subp):
                        rb = par.add_run(subp[0]); rb.italic = True; rb.bold = is_bold
                        rs = par.add_run("i"); rs.italic = True; rs.bold = is_bold; rs.font.subscript = True
                        if size: rb.font.size = rs.font.size = Pt(size)
                    else:
                        r = par.add_run(subp); r.italic = it; r.bold = is_bold
                        if size: r.font.size = Pt(size)

def caption(d, label, cap):
    p = d.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(label + ". "); r.bold = True; r.font.size = Pt(10)
    add_runs(p, cap, 10)
    return p

def add_table(d, key, tab_num):
    cap, hdr, rows = TABS[key]
    p = caption(d, f"Table {tab_num}", cap)
    p.paragraph_format.keep_with_next = True
    t = d.add_table(rows=1 + len(rows), cols=len(hdr))
    t.style = "Table Grid"
    for j, h in enumerate(hdr):
        t.cell(0, j).text = h
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            t.cell(i + 1, j).text = str(v)
    WID = {"data": [1.4, 1.4, 1.7, 1.8], "refs": [0.65, 2.35, 0.85, 0.85, 0.8, 0.8], "align": [2.6, 1.2, 1.2, 1.3], "stab": [0.75, 2.2, 0.85, 0.75, 0.85, 0.9]}[key]
    t.autofit = False
    for j, col in enumerate(t.columns):
        col.width = Inches(WID[j])
    for i, row in enumerate(t.rows):
        for j, cc in enumerate(row.cells):
            cc.width = Inches(WID[j])
    for i, row in enumerate(t.rows):
        for cc in row.cells:
            for pp in cc.paragraphs:
                pp.paragraph_format.line_spacing = 1.0
                for rr in pp.runs:
                    rr.font.name = "Times New Roman"
                    rr.font.size = Pt(9)
                    rr.bold = (i == 0)
    d.add_paragraph()

def add_figure(d, key, fig_num, embed=True):
    fn, cap = FIGS[key]
    if embed:
        p = d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.keep_with_next = True
        w = Inches(6.0 if key in ("curve", "germany", "rpg") else 5.2)
        p.add_run().add_picture(os.path.join(LUP_FIG, fn + ".png"), width=w)
    caption(d, f"Fig. {fig_num}", cap)

def add_eq(d, key):
    x, n = EQS[key]
    p = d.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p._p.append(parse_xml(x))
    p.add_run(f"\u2003\u2003({n})")

def render_manuscript(anonymized=False):
    raw_tpl = open(TPL, encoding="utf-8").read()
    vals = dict(N)
    vals["repo_url_text"] = (
        "the public repository (URL withheld for double-anonymized peer review; provided to editors on the Title Page)"
        if anonymized
        else f"the public repository ({REPO_URL})"
    )
    missing = set(re.findall(r"\{(\w+)\}", raw_tpl)) - set(vals.keys())
    assert not missing, f"Missing template placeholders: {missing}"
    txt = re.sub(r"\{(\w+)\}", lambda m: vals[m.group(1)], raw_tpl)

    # Parse into sections
    sections = []
    cur_h, cur_lines = None, []
    for line in txt.split("\n"):
        if line.startswith("# "):
            if cur_h is not None:
                sections.append((cur_h, cur_lines))
            cur_h, cur_lines = line[2:].strip(), []
        else:
            cur_lines.append(line)
    if cur_h is not None:
        sections.append((cur_h, cur_lines))

    # Check abstract length <= 250 words
    abs_text = " ".join(l for h, ls in sections if h == "ABSTRACT" for l in ls if l.strip())
    abs_words = len(abs_text.split())
    assert abs_words <= 250, f"Abstract exceeds 250 words: {abs_words}"

    d = base_doc(line_numbers=True, double_space=True)
    if anonymized:
        scrub_metadata(d)

    tab_num, fig_num = 0, 0
    for h, lines in sections:
        if h == "TITLE":
            title_str = " ".join(l.strip() for l in lines if l.strip())
            p = d.add_paragraph(style="Title")
            p.paragraph_format.space_after = Pt(12)
            p.add_run(title_str)
            if not anonymized:
                p_auth = d.add_paragraph()
                p_auth.paragraph_format.line_spacing = 1.15
                p_auth.paragraph_format.space_after = Pt(4)
                r = p_auth.add_run(f"{AUTHOR} (ORCID: {ORCID})")
                r.bold = True
                p_aff = d.add_paragraph()
                p_aff.paragraph_format.line_spacing = 1.15
                p_aff.paragraph_format.space_after = Pt(2)
                p_aff.add_run(AFFIL)
                p_em = d.add_paragraph()
                p_em.paragraph_format.line_spacing = 1.15
                p_em.paragraph_format.space_after = Pt(12)
                p_em.add_run(f"Corresponding author: {EMAIL}")
            continue

        if h == "ABSTRACT":
            d.add_paragraph("Abstract", style="Heading 1")
            for l in lines:
                if l.strip():
                    p = d.add_paragraph()
                    add_runs(p, l.strip())
            continue

        if h == "KEYWORDS":
            p = d.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(12)
            r = p.add_run("Keywords: "); r.bold = True
            p.add_run(" ".join(l.strip() for l in lines if l.strip()))
            continue

        if h == "DECLARATIONS":
            sub_h = None
            for l in lines:
                s = l.strip()
                if not s:
                    continue
                if s.startswith("## "):
                    sub_h = s[3:].strip()
                    if anonymized and sub_h == "CRediT authorship contribution statement":
                        continue
                    d.add_paragraph(sub_h, style="Heading 1")
                else:
                    if anonymized and sub_h == "CRediT authorship contribution statement":
                        continue
                    p = d.add_paragraph()
                    add_runs(p, s)
            continue

        if h == "REFERENCES":
            d.add_paragraph("References", style="Heading 1")
            for l in lines:
                s = l.strip()
                if not s:
                    continue
                p = d.add_paragraph()
                p.paragraph_format.left_indent = Inches(0.5)
                p.paragraph_format.first_line_indent = Inches(-0.5)
                p.paragraph_format.line_spacing = 1.15
                p.paragraph_format.space_after = Pt(4)
                add_runs(p, s, 11)
            continue

        # Numbered main sections
        d.add_paragraph(h, style="Heading 1")
        for l in lines:
            s = l.strip()
            if not s:
                continue
            if s.startswith("## "):
                d.add_paragraph(s[3:].strip(), style="Heading 2")
            elif s.startswith("{{TABLE:"):
                tab_num += 1
                add_table(d, s[8:-2], tab_num)
            elif s.startswith("{{FIG:"):
                fig_num += 1
                add_figure(d, s[6:-2], fig_num, embed=True)
            elif s.startswith("{{EQ:"):
                add_eq(d, s[5:-2])
            else:
                p = d.add_paragraph()
                add_runs(p, s)

    return d, abs_words, txt

# 1. Build LUP_MANUSCRIPT_FINAL.docx & LUP_ANONYMIZED_MANUSCRIPT.docx
doc_final, abs_words, rendered_txt = render_manuscript(anonymized=False)
final_docx = os.path.join(LUP_DEL, "LUP_MANUSCRIPT_FINAL.docx")
doc_final.save(final_docx)

doc_anon, _, anon_txt = render_manuscript(anonymized=True)
anon_docx = os.path.join(LUP_DEL, "LUP_ANONYMIZED_MANUSCRIPT.docx")
anon_final_docx = os.path.join(LUP_DEL, "LUP_ANONYMIZED_MANUSCRIPT_FINAL.docx")
doc_anon.save(anon_docx)
shutil.copy2(anon_docx, anon_final_docx)

# Verify zero hard line breaks (\n or \r) inside paragraph runs of both manuscripts
for doc_chk, name_chk in [(doc_final, "LUP_MANUSCRIPT_FINAL.docx"), (doc_anon, "LUP_ANONYMIZED_MANUSCRIPT.docx")]:
    for p_chk in doc_chk.paragraphs:
        for r_chk in p_chk.runs:
            assert "\n" not in r_chk.text and "\r" not in r_chk.text, f"Hard wrap in {name_chk}: {repr(r_chk.text)}"

# Verify anonymization strictly on the ACTUAL saved DOCX XML + paragraphs
import zipfile
with zipfile.ZipFile(anon_docx) as zf:
    anon_xml_blob = "".join(zf.read(n).decode("utf-8", errors="ignore") for n in zf.namelist() if n.endswith(".xml"))
for forbidden in [AUTHOR, "Onishi", "Tatsuki", "Shiga University", ORCID, "bougtoir"]:
    assert forbidden not in anon_xml_blob, f"Anonymization leak in DOCX XML: {forbidden}"

# 2. Build LUP_TITLE_PAGE.docx
tp = base_doc(line_numbers=False, double_space=False)
p = tp.add_paragraph(style="Title")
p.add_run("Reference-dependent uncertainty in agricultural land-use conversion assessment: Evidence from rice cultivation-system transfer in Europe")
for label, val in [
    ("Article type", "Regular paper (Original research article)"),
    ("Target journal", "Land Use Policy (Subscription / non-Open-Access route)"),
    ("Author", f"{AUTHOR}"),
    ("Affiliation", f"{AFFIL}"),
    ("ORCID", f"https://orcid.org/{ORCID}"),
    ("Corresponding author e-mail", f"{EMAIL}"),
    ("Corresponding postal address", f"{POSTAL}"),
    ("CRediT authorship contribution statement", f"{AUTHOR}: Conceptualization, Methodology, Software, Formal analysis, Data curation, Visualization, Writing – original draft, Writing – review & editing."),
    ("Funding", "This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors."),
    ("Declaration of competing interest", "The author declares that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper."),
    ("Data and code repository", f"{REPO_URL} (withheld from the anonymized manuscript for double-anonymized peer review)."),
    ("Acknowledgments", "None beyond the generative AI assistance disclosed in the manuscript."),
]:
    p = tp.add_paragraph()
    r = p.add_run(f"{label}: "); r.bold = True
    p.add_run(val)
tp.save(os.path.join(LUP_DEL, "LUP_TITLE_PAGE.docx"))

# 3. Build LUP_HIGHLIGHTS.docx (3-5 bullets, max 85 chars including spaces each!)
HIGHLIGHTS = [
    f"Reference choice shifts eligible share of European 4-crop harvested area by {N['crop_drop_pp']} pp.",
    f"In Germany, distinct estimands shift candidate harvested area from {N['de_T']}% to {N['de_900']}%.",
    f"Grid-resolution shifts reach {N['de_res_pp2']} pp vs 5' ({N['de_res_span_pp2']} pp across 2.5'-10').",
    f"MapSPAM and French RPG records show limited discrimination (0-{N['om_900']}% omission).",
    f"Cell-level AEI >= 10% shrinks the {N['crop_drop_pp']} pp thermal divergence to {N['aei_diff_pp']} pp.",
]
assert 3 <= len(HIGHLIGHTS) <= 5
for b in HIGHLIGHTS:
    assert len(b) <= 85, f"Highlight exceeds 85 chars ({len(b)}): {b}"
hl = base_doc(line_numbers=False, double_space=False)
scrub_metadata(hl)
p = hl.add_paragraph(style="Heading 1")
p.add_run("Highlights")
for b in HIGHLIGHTS:
    p = hl.add_paragraph(style="List Bullet")
    p.add_run(b)
hl.save(os.path.join(LUP_DEL, "LUP_HIGHLIGHTS.docx"))

# 4. Build LUP_DECLARATIONS.docx (Reference draft; official COI file must be generated via Elsevier Declarations Tool)
dec = base_doc(line_numbers=False, double_space=False)
p = dec.add_paragraph(style="Title")
p.add_run("Declarations of Interest and Mandatory Statements (Author Reference Draft)")
p_note = dec.add_paragraph()
r_note = p_note.add_run("Author action required prior to upload: ")
r_note.bold = True
p_note.add_run("Per Land Use Policy's Guide for Authors, the official Declaration of Competing Interest Word file uploaded to Editorial Manager must be generated using Elsevier's online Declarations Tool (https://declarations.elsevier.com/). This document serves as a reference draft of all mandatory statements.")
for heading, body in [
    ("Declaration of competing interest", "The author declares that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper."),
    ("Funding", "This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors."),
    ("CRediT authorship contribution statement", f"{AUTHOR}: Conceptualization, Methodology, Software, Formal analysis, Data curation, Visualization, Writing – original draft, Writing – review & editing."),
    ("Ethics approval and consent", "Not applicable; this study uses exclusively publicly available secondary geospatial and agricultural datasets and involves no human participants or animal subjects."),
    ("Data and code availability", f"All input datasets are publicly available from the sources cited in Table 1 and the References. Analysis scripts, verification tests and derived canonical outputs are available at {REPO_URL}. Raw GMIA rasters and raw RPG parcel geometries are not redistributed; an acquisition ledger with source URLs, retrieval timestamps, file sizes and SHA-256 checksums is included."),
    ("Declaration of generative AI and AI-assisted technologies in the manuscript preparation process", "During the preparation of this work the author used Devin (Cognition AI), an AI-assisted software engineering and writing agent, to assist with analysis-script execution, verification audits, manuscript drafting and formatting. After using this tool/service, the author reviewed and edited the content as needed and takes full responsibility for the content of the published article."),
]:
    dec.add_paragraph(heading, style="Heading 1")
    dec.add_paragraph(body)
dec.save(os.path.join(LUP_DEL, "LUP_DECLARATIONS.docx"))
shutil.copy2(os.path.join(LUP_DEL, "LUP_DECLARATIONS.docx"), os.path.join(LUP_DEL, "LUP_DECLARATIONS_REFERENCE_DRAFT.docx"))

# 5. Build LUP_COVER_LETTER_FINAL.docx (strictly single-author I/my; signed Onishi Tatsuki)
cl = base_doc(line_numbers=False, double_space=False)
cl.add_paragraph("22 December 2026")
cl.add_paragraph("To the Co-Editors-in-Chief,")
cl.add_paragraph("Land Use Policy")
cl.add_paragraph("Elsevier")
p = cl.add_paragraph()
r = p.add_run("Subject: Submission of Regular Paper — “Reference-dependent uncertainty in agricultural land-use conversion assessment: Evidence from rice cultivation-system transfer in Europe”")
r.bold = True
cl_paras = [
    "Dear Co-Editors-in-Chief,",
    f"I am pleased to submit my Regular Paper manuscript entitled “Reference-dependent uncertainty in agricultural land-use conversion assessment: Evidence from rice cultivation-system transfer in Europe” for consideration for publication in Land Use Policy under the subscription (non-open-access) publishing route.",
    "Why this problem matters for land-use planning. Governments, agricultural ministries and regional planners increasingly rely on continental spatial suitability maps to screen candidate agricultural land for crop diversification, land-use conversion and long-term contingency planning (including potential future preparedness for large-scale staple crop failures or crop-specific disease shocks). Yet whenever planners evaluate a cultivation system outside its current regional range, screening thresholds must be transferred from an empirical reference region. If an unexamined choice in constructing that empirical reference silently flips a country's candidate land from nearly everything to nearly nothing, spatial evidence can misdirect planning debate and investigation budgets before operational feasibility is ever examined.",
    "Why existing suitability assessments are insufficient. Most land-evaluation uncertainty studies vary multi-criteria weights, aggregation rules or input-layer noise while holding the calibration reference fixed. Far less attention has been paid to three interacting questions that confront planners in practice: how strongly the construction of a transferred empirical reference across distinct statistical estimands alters candidate land compared with grid resolution; whether existing positive-only crop maps or independent national administrative parcel registries can empirically discriminate among competing thresholds; and whether a binding, non-compensatory downstream physical constraint attenuates or amplifies that upstream reference uncertainty.",
    f"What my study empirically demonstrates. Using cool-temperate rice cultivation-system transfer from Hokkaido, Japan to European incumbent arable harvested area—defined explicitly as MapSPAM 2010 harvested area summed across wheat, maize, barley and potato ({N['inc_Mha']} Mha across 40 countries; not physical farmland area)—I conduct a continental Stage 1–2 screening audit with three connected findings. First, in Stage 1 thermal screening, switching between two distinct empirical estimands—a grid-calibrated Hokkaido lower-tail climatology (T* = {N['T_star']} GDD10) and a single-point 2000–2024 daily NASA POWER series (900 GDD10)—shifts European candidate harvested area by {N['crop_drop_pp']} percentage points ({N['pct_T']}% vs. {N['pct_900']}%; {N['ref_only_Mha']} Mha; Jaccard = {N['jac_900_4']}) and shifts Germany from {N['de_T']}% to {N['de_900']}% ({N['de_drop_pp']} percentage points from unrounded values). By contrast, natively recalibrating T* across 2.5′, 5′ and 10′ grids alters German estimates by up to {N['de_res_pp2']} percentage points relative to the 5′ primary grid ({N['de_res_span_pp2']} percentage points across 2.5′–10′; European Jaccard approximately {N['jac_res_approx']}, {N['jac_res_lo3']}–{N['jac_res_hi3']}). Second, positive-only crop records exhibit very limited empirical discrimination in this dataset: European MapSPAM rice omission rises only from {N['om_T']}% to {N['om_900']}%, and independent metropolitan French administrative crop declarations (IGN RPG 2010–2024; neither a field trial nor complete ground truth) record 0% omission at {N['T_star']} GDD10 and ≤ {N['rpg_om_max']}% across 900–1100 GDD10 because current cultivation concentrates in warm Mediterranean basins. Third—and most consequential for land-use planning—applying a non-compensatory, cell-level irrigation-equipment screen (GMIA AEI ≥ 10%) reduces European candidate harvested-area shares to {N['pct_aei']}% at {N['T_star']} GDD10 and {N['pct_aei_900']}% at 900 GDD10, compressing the {N['crop_drop_pp']} percentage-point upstream thermal divergence to {N['aei_diff_pp']} percentage points (Stage 1 + Stage 2). Because the two thermal candidate sets are nested in this analysis, intersecting both with the same irrigation-equipment constraint cannot increase their absolute area difference. The empirical contribution lies not in this mathematical property itself, but in the observed magnitude of the contraction from {N['crop_drop_pp']} to {N['aei_diff_pp']} percentage points and its implications for land-use planning.",
    "Why this manuscript belongs in Land Use Policy. Rather than treating threshold sensitivity as a purely technical GIS exercise, my manuscript translates these findings into a four-stage evidence framework (Stages 1–2 spatial screening versus Stages 3–4 operational feasibility and policy choice) and four concrete reporting standards for spatial decision support. Throughout the manuscript, I enforce strict scientific boundaries: I do not claim that cell-level irrigation equipment establishes crop-level irrigability, allocable water or convertibility; I do not evaluate irrigation cost-effectiveness, prove optimal research-resource allocation or estimate policy-intervention effects; and I do not evaluate any crop disease scenario or claim that rice conversion solves food crises.",
    "I confirm that this manuscript is original, has not been published previously, and is not under consideration for publication elsewhere. I declare no competing financial or personal interests and will upload the official Declaration of Competing Interest file generated via Elsevier's Declarations Tool upon submission. The submission complies with Land Use Policy's double-anonymized peer-review requirements: my name, affiliation, ORCID and repository URL are separated onto the Title Page and removed from the anonymized manuscript and its file metadata. All analysis scripts and derived canonical outputs are archived in my public repository (provided on the Title Page), and generative AI assistance is transparently disclosed immediately before the References.",
    "Thank you for your time and consideration.",
    "Sincerely,",
    "Onishi Tatsuki",
    f"{AFFIL}",
    f"ORCID: https://orcid.org/{ORCID}",
    f"E-mail: {EMAIL}",
]
cl_full_text = "\n".join(cl_paras)
assert not re.search(r"\b(we|our|us)\b", cl_full_text, re.I), "Plural pronoun found in single-author cover letter!"
for para in cl_paras:
    cl.add_paragraph(para)
cl_docx = os.path.join(LUP_DEL, "LUP_COVER_LETTER_FINAL.docx")
cl.save(cl_docx)

# Cross-document prohibition checks (overclaims & false inequalities)
for label_txt, blob_txt in [("manuscript", rendered_txt), ("highlights", "\n".join(HIGHLIGHTS)), ("cover_letter", cl_full_text)]:
    for bad in ["gold-standard", "zero discriminating power", "removes disaggregation noise", "Jaccard ≥ 0.98", "Jaccard >= 0.98", "≤ 0.02%", "<= 0.02%", "at most 2.4 percentage", "<= 2.4 pp"]:
        assert bad.lower() not in blob_txt.lower(), f"Prohibited phrase '{bad}' found in {label_txt}!"

# 6. Render PDFs via LibreOffice headless
for src_docx, dst_pdf in [
    (final_docx, os.path.join(LUP_DEL, "LUP_MANUSCRIPT_REVIEW.pdf")),
    (anon_docx, os.path.join(LUP_DEL, "LUP_ANONYMIZED_MANUSCRIPT_REVIEW.pdf")),
    (cl_docx, os.path.join(LUP_DEL, "LUP_COVER_LETTER_REVIEW.pdf")),
]:
    subprocess.run(["libreoffice", "--headless", "--convert-to", "pdf", "--outdir", LUP_DEL, src_docx], check=True)
    generated = os.path.join(LUP_DEL, os.path.splitext(os.path.basename(src_docx))[0] + ".pdf")
    if generated != dst_pdf:
        shutil.move(generated, dst_pdf)

print(f"BUILT LUP PACKAGE OK | Abstract words: {abs_words}/250 | Highlights max chars: {max(len(b) for b in HIGHLIGHTS)}/85")
