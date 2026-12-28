import math
def run(cfg,ed):
    p,a=cfg["paper_inputs"],cfg["assumptions"]; passed=[]; warnings=[]; errors=[]
    ri=p["chamber_inner_diameter_mm"]/2; c=a["chip"]
    if p["chamber_height_mm"]==300 and 2*ri==360: passed.append("Paper chamber dimensions preserved: 300 x 360 mm.")
    if p["electrode_gap_mm"]<=p["electrode_gap_max_mm"]: passed.append("Electrode gap is within stated maximum.")
    if a["electrode_diameter_mm"]<2*ri: passed.append("Electrode diameter fits chamber bore.")
    if math.hypot(c["width_mm"],c["thickness_mm"])+2*a["collision_clearance_mm"]<=a["port_bore_diameter_mm"]["63CF"]:
        passed.append("Chip cross-section clears nominal 63CF bore.")
    else: errors.append("Chip cross-section does not clear 63CF bore.")
    if c["carrier_width_mm"]+2*a["collision_clearance_mm"]<=a["port_bore_diameter_mm"]["63CF"]:
        passed.append("Carrier width clears nominal 63CF bore.")
    else: errors.append("Carrier width does not clear nominal 63CF bore.")
    if c["chip_face_radius_from_axis_mm"]>a["electrode_diameter_mm"]/2: passed.append("Chip face is outside electrode radial footprint.")
    else: errors.append("Chip face intersects electrode radial footprint.")
    warnings += ["CF flange dimensions are simplified assumptions, not certified CF standard drawings.",
                 "Port-to-port, external-envelope and moving-arm collision checks require detailed CAD review.",
                 "No stress, buckling, vacuum sealing, conductance, RF, thermal or electrical safety analysis is performed."]
    return {"status":"PASS_WITH_WARNINGS" if not errors else "FAIL","passed":passed,"warnings":warnings,"errors":errors}
