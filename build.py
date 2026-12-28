from pathlib import Path
import json,argparse,cadquery as cq
from plasmacore_cad.shell import build as shell_build
from plasmacore_cad.ports import build as ports_build
from plasmacore_cad.electrodes import build as electrodes_build
from plasmacore_cad.chip_slot import build as chip_build
from plasmacore_cad.external_components import build as external_build
from plasmacore_cad.checks import run as checks_run

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--view",action="store_true"); args=ap.parse_args()
    cfg=json.loads(Path("config.json").read_text(encoding="utf-8")); out=Path("output/geometry"); out.mkdir(parents=True,exist_ok=True)
    shell=shell_build(cfg); electrodes=electrodes_build(cfg); ports,cutters=ports_build(cfg,electrodes["measurement_z"])
    shell["shell_with_port_openings"]=shell["shell"]
    for cut in cutters: shell["shell_with_port_openings"]=shell["shell_with_port_openings"].cut(cut)
    chip=chip_build(cfg,electrodes["measurement_z"]); external=external_build(cfg)
    parts={**shell,**{n+"_tube":v["tube"] for n,v in ports.items()},**{n+"_flange":v["flange"] for n,v in ports.items()},
           **{n+"_viewport_window":v["viewport_window"] for n,v in ports.items() if "viewport_window" in v},
           **{k:v for k,v in electrodes.items() if hasattr(v,"val")},**chip,**external}
    for name,shape in parts.items(): cq.exporters.export(shape,str(out/(name+".stl")),tolerance=.15,angularTolerance=.15)
    compound=cq.Compound.makeCompound([s.val() for s in parts.values()])
    step=out/"plasmacore_concept_assembly.step"; stl=out/"plasmacore_concept_assembly.stl"
    cq.exporters.export(compound,str(step)); cq.exporters.export(compound,str(stl),tolerance=.15,angularTolerance=.15)
    checks=checks_run(cfg,electrodes)
    report={"checks":checks,"component_count":len(parts),"step":str(step),"stl":str(stl),
            "paper_inputs":cfg["paper_inputs"],"assumptions":cfg["assumptions"]}
    (out/"build_report.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(json.dumps({"status":checks["status"],"component_count":len(parts),"checks":checks,"step":str(step),"stl":str(stl)},indent=2))
    if args.view:
        from plasmacore_cad.viewer import show
        show(stl)
if __name__=="__main__": main()
