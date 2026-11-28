"""Split and merge this presentation without flattening slides or losing SVG/notes.

    python pptx_parts.py split
    python pptx_parts.py merge

Edit files under pptx-parts/ independently. Merge uses the order in manifest.json.
Only Python's standard library is needed.
"""

import argparse
from copy import deepcopy
import json
from pathlib import Path
import posixpath
import tempfile
from urllib.parse import quote, unquote, urlsplit
import zipfile
import xml.etree.ElementTree as ET


BASE = Path(__file__).resolve().parent
DECK = BASE / "Vai-tro-cua-tam-nang-co-hinh.pptx"
PARTS = BASE / "pptx-parts"
MANIFEST = PARTS / "manifest.json"
P = "http://schemas.openxmlformats.org/presentationml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"
APP = "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"
ET.register_namespace("p", P)
ET.register_namespace("r", R)
ET.register_namespace("a", "http://schemas.openxmlformats.org/drawingml/2006/main")
GROUPS = [
    ("00-mo-dau.pptx", "Mở đầu, thành viên và mục lục", 1, 3),
    ("01-tong-quat.pptx", "I. Tổng quát", 4, 4),
    ("02-co-che.pptx", "II. Cơ chế", 5, 8),
    ("03-loi-ich.pptx", "III. Lợi ích", 9, 15),
    ("04-tac-hai.pptx", "IV. Tác hại", 16, 16),
    ("05-ranh-gioi-an-toan.pptx", "V. Ranh giới an toàn", 17, 20),
    ("06-hoi-dap.pptx", "VI. Hỏi đáp", 21, 21),
    ("07-tai-lieu-tham-khao.pptx", "Tài liệu tham khảo", 22, 22),
]


def xml_bytes(root):
    # Office importers expect the OPC roots in their default namespaces.
    namespace = root.tag.split("}", 1)[0].lstrip("{")
    if namespace in (REL, CT, APP):
        ET.register_namespace("", namespace)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def read_zip(path):
    with zipfile.ZipFile(path) as archive:
        if archive.testzip() is not None:
            raise ValueError(f"Invalid ZIP: {path}")
        return {name: archive.read(name) for name in archive.namelist() if not name.endswith("/")}


def rels_name(part):
    if not part:
        return "_rels/.rels"
    return posixpath.join(posixpath.dirname(part), "_rels", posixpath.basename(part) + ".rels")


def relationship_target(part, target):
    parsed = urlsplit(target)
    path = unquote(parsed.path)
    resolved = posixpath.normpath(path.lstrip("/") if path.startswith("/") else
                                 posixpath.join(posixpath.dirname(part), path))
    if resolved.startswith("../"):
        raise ValueError(f"Unsafe relationship target: {target}")
    return resolved


def relationships(files, part):
    name = rels_name(part)
    return ET.fromstring(files[name]) if name in files else ET.Element(f"{{{REL}}}Relationships")


def presentation(files):
    root = relationships(files, "")
    office = next(r for r in root if r.get("Type", "").endswith("/officeDocument"))
    name = relationship_target("", office.get("Target"))
    document = ET.fromstring(files[name])
    rels = relationships(files, name)
    by_id = {r.get("Id"): r for r in rels}
    slides = list(document.find(f"{{{P}}}sldIdLst"))
    slide_parts = [relationship_target(name, by_id[s.get(f"{{{R}}}id")].get("Target")) for s in slides]
    return name, document, rels, slides, slide_parts


def remove_sections(document):
    for parent in document.iter():
        for child in list(parent):
            if child.tag.rsplit("}", 1)[-1] == "sectionLst":
                parent.remove(child)


def reachable(files):
    keep = {"[Content_Types].xml"}
    pending = [""]
    visited = set()
    while pending:
        part = pending.pop()
        if part in visited:
            continue
        visited.add(part)
        if part:
            if part not in files:
                raise ValueError(f"Missing package part: {part}")
            keep.add(part)
        relfile = rels_name(part)
        if relfile not in files:
            continue
        keep.add(relfile)
        for relationship in ET.fromstring(files[relfile]):
            if relationship.get("TargetMode") == "External":
                continue
            target = relationship_target(part, relationship.get("Target"))
            if target not in visited:
                pending.append(target)
    return keep


def prune(files):
    keep = reachable(files)
    content_types = ET.fromstring(files["[Content_Types].xml"])
    for element in list(content_types):
        if element.tag == f"{{{CT}}}Override":
            part = unquote(element.get("PartName").lstrip("/"))
            if part not in keep:
                content_types.remove(element)
    result = {name: data for name, data in files.items() if name in keep}
    result["[Content_Types].xml"] = xml_bytes(content_types)
    return result


def set_slide_count(files, count):
    for name in list(files):
        if name.endswith("docProps/app.xml"):
            root = ET.fromstring(files[name])
            node = root.find(f"{{{APP}}}Slides")
            if node is not None:
                node.text = str(count)
                files[name] = xml_bytes(root)


def write_zip(path, files):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, suffix=".pptx", delete=False) as handle:
        temporary = Path(handle.name)
    try:
        with zipfile.ZipFile(temporary, "w", zipfile.ZIP_DEFLATED) as archive:
            for name, content in files.items():
                archive.writestr(name, content)
        read_zip(temporary)
        temporary.replace(path)
    finally:
        if temporary.exists():
            temporary.unlink()


def split(source, force=False):
    if MANIFEST.exists() and not force:
        raise ValueError("Parts already exist. Edit them and run merge; split --force would overwrite edits.")
    files = read_zip(source)
    name, original, original_rels, all_slides, _ = presentation(files)
    if len(all_slides) != 22:
        raise ValueError("This initial split expects 22 slides. Change GROUPS for another deck.")
    manifest = {"source": source.name, "output": DECK.name, "parts": []}
    pending_outputs = []
    for filename, title, start, end in GROUPS:
        path = PARTS / filename
        if path.exists() and not force:
            raise ValueError(f"Refusing to overwrite {path.name}; use --force only intentionally.")
        selected = all_slides[start - 1:end]
        ids = {s.get(f"{{{R}}}id") for s in selected}
        document = deepcopy(original)
        slide_list = document.find(f"{{{P}}}sldIdLst")
        for slide in list(slide_list):
            if slide.get(f"{{{R}}}id") not in ids:
                slide_list.remove(slide)
        remove_sections(document)
        rels = deepcopy(original_rels)
        for relation in list(rels):
            if relation.get("Type", "").endswith("/slide") and relation.get("Id") not in ids:
                rels.remove(relation)
        output = dict(files)
        output[name] = xml_bytes(document)
        output[rels_name(name)] = xml_bytes(rels)
        output = prune(output)
        set_slide_count(output, len(selected))
        pending_outputs.append((path, output))
        manifest["parts"].append({
            "file": filename, "title": title,
            "original_slides": [start, end], "initial_count": len(selected),
        })
    for path, output in pending_outputs:
        write_zip(path, output)
        print(f"{path.name}: {len(presentation(output)[3])} slides ({path.stat().st_size:,} bytes)")
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def source_part_for_rels(filename):
    parent, base = posixpath.split(filename)
    return posixpath.join(posixpath.dirname(parent), base[:-5])


def merge(destination=None):
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    entries = manifest["parts"]
    if not entries:
        raise ValueError("No parts in manifest.")
    output_path = destination or BASE / manifest["output"]
    sources = [(entry, read_zip(PARTS / entry["file"])) for entry in entries]
    if any(output_path.resolve() == (PARTS / entry["file"]).resolve() for entry in entries):
        raise ValueError("The merged output cannot overwrite an input part.")
    metadata = [presentation(files) for _, files in sources]
    base_name, document, base_rels, _, _ = metadata[0]
    document = deepcopy(document)
    base_size = document.find(f"{{{P}}}sldSz")
    dimensions = (base_size.get("cx"), base_size.get("cy"))
    for (_, _, _, _, _), (_, files) in zip(metadata, sources):
        candidate = presentation(files)[1].find(f"{{{P}}}sldSz")
        if (candidate.get("cx"), candidate.get("cy")) != dimensions:
            raise ValueError("Slide dimensions differ between parts.")
    remove_sections(document)
    slide_list = document.find(f"{{{P}}}sldIdLst")
    slide_list.clear()
    masters = document.find(f"{{{P}}}sldMasterIdLst")
    if masters is None:
        masters = ET.Element(f"{{{P}}}sldMasterIdLst")
        document.insert(0, masters)
    masters.clear()
    output = {}
    defaults = {}
    overrides = {}
    new_rels = ET.Element(f"{{{REL}}}Relationships")
    expected_slides = []
    first_mapping = None
    for index, ((entry, files), info) in enumerate(zip(sources, metadata), 1):
        pres_name, pres, pres_rels, slides, slide_parts = info
        excluded = {pres_name, rels_name(pres_name), "_rels/.rels", "[Content_Types].xml"}
        mapping = {name: f"ppt/sections/part{index:02d}/{name}" for name in files if name not in excluded}
        mapping[pres_name] = base_name
        if index == 1:
            first_mapping = mapping
        for name, data in files.items():
            if name in excluded:
                continue
            if name.endswith(".rels"):
                source_part = source_part_for_rels(name)
                relation_xml = ET.fromstring(data)
                for rel in relation_xml:
                    if rel.get("TargetMode") == "External":
                        continue
                    target = relationship_target(source_part, rel.get("Target"))
                    if target not in mapping:
                        raise ValueError(f"Cannot map {name} -> {target}")
                    parsed = urlsplit(rel.get("Target"))
                    suffix = ("#" + parsed.fragment) if parsed.fragment else ""
                    relative = posixpath.relpath(mapping[target], posixpath.dirname(mapping[source_part]))
                    rel.set("Target", quote(relative, safe="/:@-._~") + suffix)
                data = xml_bytes(relation_xml)
            output[mapping[name]] = data
        types = ET.fromstring(files["[Content_Types].xml"])
        for item in types:
            if item.tag == f"{{{CT}}}Default":
                ext, ctype = item.get("Extension"), item.get("ContentType")
                if ext in defaults and defaults[ext] != ctype:
                    raise ValueError(f"Conflicting content type: {ext}")
                defaults[ext] = ctype
            else:
                part = unquote(item.get("PartName").lstrip("/"))
                if part in mapping and part != pres_name:
                    overrides[mapping[part]] = item.get("ContentType")
        by_id = {rel.get("Id"): rel for rel in pres_rels}
        if index == 1:
            for rel in pres_rels:
                if rel.get("Type", "").endswith(("/slide", "/slideMaster")):
                    continue
                copied = deepcopy(rel)
                if copied.get("TargetMode") != "External":
                    target = relationship_target(pres_name, copied.get("Target"))
                    copied.set("Target", quote(posixpath.relpath(mapping[target], posixpath.dirname(base_name)), safe="/:@-._~"))
                new_rels.append(copied)
        source_masters = pres.find(f"{{{P}}}sldMasterIdLst")
        if source_masters is not None:
            for master in source_masters:
                relation = by_id[master.get(f"{{{R}}}id")]
                rid = f"rIdImportedMaster{index}_{len(masters)}"
                copied_rel = deepcopy(relation)
                copied_rel.set("Id", rid)
                target = relationship_target(pres_name, relation.get("Target"))
                copied_rel.set("Target", posixpath.relpath(mapping[target], posixpath.dirname(base_name)))
                new_rels.append(copied_rel)
                ET.SubElement(masters, f"{{{P}}}sldMasterId", {
                    "id": str(2147483648 + len(masters)), f"{{{R}}}id": rid,
                })
        for source_slide, slide_part in zip(slides, slide_parts):
            relation = by_id[source_slide.get(f"{{{R}}}id")]
            rid = f"rIdImportedSlide{len(slide_list) + 1}"
            copied_rel = deepcopy(relation)
            copied_rel.set("Id", rid)
            copied_rel.set("Target", posixpath.relpath(mapping[slide_part], posixpath.dirname(base_name)))
            new_rels.append(copied_rel)
            ET.SubElement(slide_list, f"{{{P}}}sldId", {
                "id": str(256 + len(slide_list)), f"{{{R}}}id": rid,
            })
            expected_slides.append(files[slide_part])
        print(f"Merge {entry['file']}: {len(slides)} slides")
    root_relationships = relationships(sources[0][1], "")
    for rel in root_relationships:
        if rel.get("TargetMode") == "External":
            continue
        target = relationship_target("", rel.get("Target"))
        rel.set("Target", first_mapping[target])
    output["_rels/.rels"] = xml_bytes(root_relationships)
    output[base_name] = xml_bytes(document)
    output[rels_name(base_name)] = xml_bytes(new_rels)
    overrides[base_name] = "application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"
    types = ET.Element(f"{{{CT}}}Types")
    for ext, ctype in defaults.items():
        ET.SubElement(types, f"{{{CT}}}Default", {"Extension": ext, "ContentType": ctype})
    for name, ctype in overrides.items():
        ET.SubElement(types, f"{{{CT}}}Override", {
            "PartName": "/" + quote(name, safe="/:@-._~"), "ContentType": ctype,
        })
    output["[Content_Types].xml"] = xml_bytes(types)
    output = prune(output)
    set_slide_count(output, len(expected_slides))
    merged_slide_parts = presentation(output)[4]
    if [output[name] for name in merged_slide_parts] != expected_slides:
        raise ValueError("Slide content changed during merge.")
    write_zip(output_path, output)
    print(f"Created {output_path.name}: {len(expected_slides)} slides ({output_path.stat().st_size:,} bytes)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    split_command = commands.add_parser("split", help="Initial split; does not overwrite existing parts.")
    split_command.add_argument("--source", type=Path, default=DECK)
    split_command.add_argument("--force", action="store_true", help="Overwrite part files intentionally.")
    merge_command = commands.add_parser("merge", help="Rebuild the combined deck from edited parts.")
    merge_command.add_argument("--output", type=Path, help="Optional output path.")
    args = parser.parse_args()
    if args.command == "split":
        split(args.source, args.force)
    else:
        merge(args.output)


if __name__ == "__main__":
    main()
