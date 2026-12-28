#!/usr/bin/env python3
"""
build_bpmn.py: sinh sơ đồ BPMN 2.0 (kèm DI), draw.io hoặc SVG từ một file JSON.

Cách dùng:
    python build_bpmn.py spec.json out.bpmn [--flavor omg|camunda]
                                            [--orientation horizontal|vertical]
                                            [--format bpmn|drawio|svg]
                                            [--no-message-flows]

Script tự tính bố cục, người viết spec chỉ cần mô tả nghiệp vụ.
Hợp đồng JSON nằm ở references/spec-schema.md.

(c) 2026 Phúc NT · BA Zone. MIT License.
"""
import argparse
import html
import json
import re
import sys

# ---------- hằng số hình học ----------
LANE_T = {True: 180, False: 180}   # bề dày lane (True = sơ đồ ngang)
STEP = {True: 170, False: 140}     # khoảng cách giữa hai node liên tiếp
HEADER = 30                        # dải nhãn của pool / lane
MARGIN = 80                        # từ dải nhãn tới tâm node đầu tiên
GAP_POOLS = 60
BLACK_BOX_T = 70
ORIGIN = 40

TASK_TYPES = {
    "task", "userTask", "serviceTask", "sendTask", "receiveTask",
    "manualTask", "businessRuleTask", "scriptTask", "callActivity",
    "subProcess",
}
EVENT_TYPES = {"startEvent", "intermediateCatchEvent", "intermediateThrowEvent",
               "endEvent", "boundaryEvent"}
GATEWAY_TYPES = {"exclusiveGateway", "parallelGateway", "inclusiveGateway",
                 "eventBasedGateway", "complexGateway"}
EVENT_DEFS = {
    "message": "messageEventDefinition",
    "timer": "timerEventDefinition",
    "error": "errorEventDefinition",
    "signal": "signalEventDefinition",
    "escalation": "escalationEventDefinition",
    "conditional": "conditionalEventDefinition",
    "compensation": "compensateEventDefinition",
    "cancel": "cancelEventDefinition",
    "terminate": "terminateEventDefinition",
    "link": "linkEventDefinition",
}
EVENT_MARKS = {"message": "\u2709", "timer": "\u23F1", "error": "\u26A1",
               "signal": "\u25B2", "escalation": "\u2191", "conditional": "\u2261",
               "compensation": "\u25C0\u25C0", "cancel": "\u2715",
               "terminate": "\u25CF", "link": "\u2192"}
GATEWAY_MARKS = {"exclusiveGateway": "\u00D7", "parallelGateway": "+",
                 "inclusiveGateway": "\u25CB", "eventBasedGateway": "\u2B20",
                 "complexGateway": "*"}
ID_RE = re.compile(r"^[^\W\d][\w.\-]*$")


class SpecError(Exception):
    pass


def esc(s):
    return html.escape(str(s), quote=True) if s is not None else ""


def node_size(t):
    if t in EVENT_TYPES:
        return 36, 36
    if t in GATEWAY_TYPES:
        return 50, 50
    return 100, 80


# ---------- kiểm tra spec ----------
def validate(spec):
    errors, ids = [], set()

    def claim(i, what):
        if not isinstance(i, str) or not ID_RE.match(i):
            errors.append(f"{what}: id '{i}' không hợp lệ (bắt đầu bằng chữ, không có khoảng trắng)")
        elif i in ids:
            errors.append(f"{what}: id '{i}' bị trùng")
        ids.add(i)

    pools = spec.get("pools")
    if not pools:
        raise SpecError("Spec phải có ít nhất một pool.")
    node_pool, pool_ids = {}, set()
    for p in pools:
        claim(p.get("id"), "pool")
        pool_ids.add(p.get("id"))
        lane_ids = [l.get("id") for l in p.get("lanes") or []]
        for l in lane_ids:
            claim(l, "lane")
        for n in p.get("nodes", []):
            claim(n.get("id"), "node")
            node_pool[n.get("id")] = p.get("id")
            if n.get("type") not in TASK_TYPES | EVENT_TYPES | GATEWAY_TYPES:
                errors.append(f"node {n.get('id')}: type '{n.get('type')}' không được hỗ trợ")
            if "lane" in n and n["lane"] not in lane_ids:
                errors.append(f"node {n.get('id')}: lane '{n['lane']}' không thuộc pool {p.get('id')}")
        by_id = {n.get("id"): n for n in p.get("nodes", [])}
        for n in p.get("nodes", []):
            if n.get("type") == "boundaryEvent":
                host = by_id.get(n.get("attachedTo"))
                if not host or host.get("type") not in TASK_TYPES:
                    errors.append(f"boundaryEvent {n.get('id')}: cần 'attachedTo' là một task cùng pool")
    for f in spec.get("flows", []):
        s, t = f.get("source"), f.get("target")
        if s not in node_pool or t not in node_pool:
            errors.append(f"flow {s} -> {t}: node không tồn tại")
        elif node_pool[s] != node_pool[t]:
            errors.append(f"flow {s} -> {t}: sequence flow không được cắt ngang pool")
    for m in spec.get("message_flows", []):
        s, t = m.get("source"), m.get("target")
        ps = node_pool.get(s, s if s in pool_ids else None)
        pt = node_pool.get(t, t if t in pool_ids else None)
        if ps is None or pt is None:
            errors.append(f"message flow {s} -> {t}: đầu nối không tồn tại")
        elif ps == pt:
            errors.append(f"message flow {s} -> {t}: phải nối hai pool khác nhau")
    if errors:
        raise SpecError("\n".join(errors))


# ---------- bố cục ----------
# Mọi phép tính dùng hệ (f, c): f chạy dọc theo luồng, c vuông góc với luồng.
# Sơ đồ ngang: (x, y) = (f, c). Sơ đồ dọc: (x, y) = (c, f).
class Layout:
    def __init__(self, spec, orientation, gen_msg_flows):
        self.spec = spec
        self.horiz = orientation != "vertical"
        self.shapes = []   # pool, lane, node
        self.edges = []
        self.box = {}      # id -> (f giữa, c giữa, nửa f, nửa c)
        self.pool_of = {}
        self._place()
        self._route(gen_msg_flows)

    def xy(self, f, c):
        return (int(f), int(c)) if self.horiz else (int(c), int(f))

    def _add(self, kind, i, f, c, lf, lc, **extra):
        x, y = self.xy(f, c)
        w, h = (lf, lc) if self.horiz else (lc, lf)
        self.shapes.append(dict(kind=kind, id=i, x=x, y=y, w=int(w), h=int(h), **extra))
        self.box[i] = (f + lf / 2, c + lc / 2, lf / 2, lc / 2)

    def _place(self):
        pools = self.spec["pools"]
        step = STEP[self.horiz]
        columns = max([sum(n["type"] != "boundaryEvent" for n in p.get("nodes", []))
                       for p in pools] + [1])
        length = 2 * HEADER + 2 * MARGIN + (columns - 1) * step
        c = ORIGIN
        for p in pools:
            pid = p["id"]
            lanes = p.get("lanes") or []
            nodes = p.get("nodes", [])
            empty = not nodes and not lanes
            thick = BLACK_BOX_T if empty else max(1, len(lanes)) * LANE_T[self.horiz]
            self._add("pool", pid, ORIGIN, c, length, thick,
                      name=p.get("name", ""), parent=None)
            self.pool_of[pid] = pid
            lane_start = {}
            for li, lane in enumerate(lanes):
                lc = c + li * LANE_T[self.horiz]
                lane_start[lane["id"]] = lc
                self._add("lane", lane["id"], ORIGIN + HEADER, lc,
                          length - HEADER, LANE_T[self.horiz],
                          name=lane.get("name", ""), parent=pid)
            col = 0
            by_id = {n["id"]: n for n in nodes}
            ordered = sorted(nodes, key=lambda n: n["type"] == "boundaryEvent")
            for n in ordered:
                w, h = node_size(n["type"])
                lf, lc = (w, h) if self.horiz else (h, w)
                if n["type"] == "boundaryEvent":
                    host = by_id[n["attachedTo"]]
                    hf, hc, hhf, hhc = self.box[host["id"]]
                    cf, cc = hf + hhf / 2, hc + hhc
                    lane = self._lane_of(host, lanes)
                else:
                    lane = self._lane_of(n, lanes)
                    cf = ORIGIN + 2 * HEADER + MARGIN + col * step
                    cc = lane_start.get(lane, c) + LANE_T[self.horiz] / 2
                    col += 1
                self._add("node", n["id"], cf - lf / 2, cc - lc / 2, lf, lc,
                          name=n.get("name", ""), parent=lane or pid, node=n)
                self.pool_of[n["id"]] = pid
            c += thick + GAP_POOLS

    @staticmethod
    def _lane_of(n, lanes):
        return n.get("lane", lanes[0]["id"]) if lanes else None

    # ----- đi dây -----
    def _clear(self, pts, skip):
        """True nếu đường gấp khúc không xuyên qua node nào khác."""
        for s in self.shapes:
            if s["kind"] != "node" or s["id"] in skip:
                continue
            f, c, hf, hc = self.box[s["id"]]
            for (f1, c1), (f2, c2) in zip(pts, pts[1:]):
                if (min(f1, f2) < f + hf and max(f1, f2) > f - hf and
                        min(c1, c2) < c + hc and max(c1, c2) > c - hc):
                    return False
        return True

    def _sequence_points(self, a, b, from_gateway):
        fa, ca, haf, hac = self.box[a]
        fb, cb, hbf, hbc = self.box[b]
        d = 1 if fb >= fa else -1
        sc = 1 if cb >= ca else -1
        options = []
        if abs(ca - cb) < 1:
            if d > 0:
                options.append([(fa + haf, ca), (fb - hbf, cb)])
        elif abs(fa - fb) < 1:
            options.append([(fa, ca + sc * hac), (fb, cb - sc * hbc)])
        else:
            along = [(fa + d * haf, ca), (fb, ca), (fb, cb - sc * hbc)]
            across = [(fa, ca + sc * hac), (fa, cb), (fb - d * hbf, cb)]
            options += [across, along] if from_gateway else [along, across]
        for pts in options:
            if self._clear(pts, {a, b}):
                return pts
        # đi vòng qua khoảng trống bên dưới hàng của node nguồn
        gutter = max(ca + hac, cb + hbc) + 25 if abs(ca - cb) < 1 else ca + sc * (hac + 25)
        sb = 1 if gutter >= cb else -1
        return [(fa, ca + (1 if gutter >= ca else -1) * hac), (fa, gutter),
                (fb, gutter), (fb, cb + sb * hbc)]

    def _message_points(self, a, b):
        fa, ca, haf, hac = self.box[a]
        fb, cb, hbf, hbc = self.box[b]
        if self.pool_of[a] == a:           # đầu nguồn là cả pool
            fa = fb - 15
        if self.pool_of[b] == b:           # đầu đích là cả pool
            fb = fa + 15
        if self.pool_of[a] != a:
            fa += 15 if self.pool_of[b] != b else 0
        d = 1 if cb > ca else -1
        _, pc, _, phc = self.box[self.pool_of[b]]
        gap = pc - d * (phc + GAP_POOLS / 2)
        return [(fa, ca + d * hac), (fa, gap), (fb, gap), (fb, cb - d * hbc)]

    def _route(self, gen_msg_flows):
        used = set()

        def unique(base):
            i, k = base, 2
            while i in used:
                i, k = f"{base}_{k}", k + 1
            used.add(i)
            return i

        types = {s["id"]: s["node"]["type"] for s in self.shapes if s["kind"] == "node"}
        for f in self.spec.get("flows", []):
            s, t = f["source"], f["target"]
            pts = self._sequence_points(s, t, types[s] in GATEWAY_TYPES)
            self.edges.append(dict(kind="seq", id=unique(f"Flow_{s}_{t}"), src=s, tgt=t,
                                   name=f.get("name", ""), flow=f,
                                   pts=[self.xy(*p) for p in pts]))
        if gen_msg_flows:
            for m in self.spec.get("message_flows", []):
                s, t = m["source"], m["target"]
                self.edges.append(dict(kind="msg", id=unique(f"MsgFlow_{s}_{t}"), src=s,
                                       tgt=t, name=m.get("name", ""), flow=m,
                                       pts=[self.xy(*p) for p in self._message_points(s, t)]))


# ---------- BPMN 2.0 XML ----------
def participant_id(layout, i):
    return f"Participant_{i}" if layout.pool_of.get(i) == i else i


def to_bpmn(spec, layout, flavor):
    ns = ('xmlns="http://www.omg.org/spec/BPMN/20100524/MODEL" '
          'xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI" '
          'xmlns:dc="http://www.omg.org/spec/DD/20100524/DC" '
          'xmlns:di="http://www.omg.org/spec/DD/20100524/DI" '
          'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"')
    if flavor == "camunda":
        ns += (' xmlns:zeebe="http://camunda.org/schema/zeebe/1.0"'
               ' xmlns:modeler="http://camunda.org/schema/modeler/1.0"'
               ' modeler:executionPlatform="Camunda Cloud"'
               ' modeler:executionPlatformVersion="8.0.0"')
    seq = [e for e in layout.edges if e["kind"] == "seq"]
    collab, procs = [], []
    for p in spec["pools"]:
        pid, lanes, nodes = p["id"], p.get("lanes") or [], p.get("nodes", [])
        name = esc(p.get("name", ""))
        if not nodes and not lanes:
            collab.append(f'    <participant id="Participant_{pid}" name="{name}" />')
            continue
        collab.append(f'    <participant id="Participant_{pid}" name="{name}" '
                      f'processRef="Process_{pid}" />')
        x = [f'  <process id="Process_{pid}" isExecutable="false">']
        if lanes:
            x.append(f'    <laneSet id="LaneSet_{pid}">')
            owner = {s["id"]: s["parent"] for s in layout.shapes if s["kind"] == "node"}
            for l in lanes:
                x.append(f'      <lane id="{l["id"]}" name="{esc(l.get("name", ""))}">')
                x += [f'        <flowNodeRef>{n["id"]}</flowNodeRef>'
                      for n in nodes if owner[n["id"]] == l["id"]]
                x.append('      </lane>')
            x.append('    </laneSet>')
        for n in nodes:
            t = n["type"]
            attrs = f'id="{n["id"]}" name="{esc(n.get("name", ""))}"'
            if t == "boundaryEvent":
                attrs += f' attachedToRef="{n["attachedTo"]}"'
                if n.get("interrupting") is False:
                    attrs += ' cancelActivity="false"'
            x.append(f'    <{t} {attrs}>')
            x += [f'      <incoming>{e["id"]}</incoming>' for e in seq if e["tgt"] == n["id"]]
            x += [f'      <outgoing>{e["id"]}</outgoing>' for e in seq if e["src"] == n["id"]]
            if t in EVENT_TYPES and n.get("event") in EVENT_DEFS:
                x.append(f'      <{EVENT_DEFS[n["event"]]} />')
            if n.get("multiInstance"):
                is_seq = "true" if n.get("sequential") else "false"
                x.append(f'      <multiInstanceLoopCharacteristics isSequential="{is_seq}" />')
            elif n.get("loop"):
                x.append('      <standardLoopCharacteristics />')
            x.append(f'    </{t}>')
        for e in seq:
            if layout.pool_of[e["src"]] != pid:
                continue
            x.append(f'    <sequenceFlow id="{e["id"]}" name="{esc(e["name"])}" '
                     f'sourceRef="{e["src"]}" targetRef="{e["tgt"]}">')
            if e["flow"].get("condition_expr"):
                x.append('      <conditionExpression xsi:type="tFormalExpression">'
                         f'{esc(e["flow"]["condition_expr"])}</conditionExpression>')
            x.append('    </sequenceFlow>')
        x.append('  </process>')
        procs.append("\n".join(x))
    for e in layout.edges:
        if e["kind"] == "msg":
            collab.append(f'    <messageFlow id="{e["id"]}" name="{esc(e["name"])}" '
                          f'sourceRef="{participant_id(layout, e["src"])}" '
                          f'targetRef="{participant_id(layout, e["tgt"])}" />')
    di = []
    for s in layout.shapes:
        ref = participant_id(layout, s["id"])
        attrs = f'bpmnElement="{ref}"'
        if s["kind"] in ("pool", "lane"):
            attrs += f' isHorizontal="{"true" if layout.horiz else "false"}"'
        elif s["node"]["type"] == "exclusiveGateway":
            attrs += ' isMarkerVisible="true"'
        di.append(f'      <bpmndi:BPMNShape id="{ref}_di" {attrs}>\n'
                  f'        <dc:Bounds x="{s["x"]}" y="{s["y"]}" width="{s["w"]}" height="{s["h"]}" />\n'
                  '      </bpmndi:BPMNShape>')
    for e in layout.edges:
        wp = "".join(f'        <di:waypoint x="{x}" y="{y}" />\n' for x, y in e["pts"])
        di.append(f'      <bpmndi:BPMNEdge id="{e["id"]}_di" bpmnElement="{e["id"]}">\n'
                  f'{wp}      </bpmndi:BPMNEdge>')
    return "\n".join(
        ['<?xml version="1.0" encoding="UTF-8"?>',
         f'<definitions {ns} id="Definitions_1" '
         'targetNamespace="http://bpmn.io/schema/bpmn" '
         'exporter="BPMN Assistant" exporterVersion="1.1">',
         '  <collaboration id="Collaboration_1">', *collab, '  </collaboration>',
         *procs,
         '  <bpmndi:BPMNDiagram id="BPMNDiagram_1">',
         '    <bpmndi:BPMNPlane id="BPMNPlane_1" bpmnElement="Collaboration_1">',
         *di,
         '    </bpmndi:BPMNPlane>', '  </bpmndi:BPMNDiagram>', '</definitions>', ''])


# ---------- draw.io ----------
def drawio_style(s, horiz):
    if s["kind"] != "node":
        return (f'swimlane;html=1;whiteSpace=wrap;startSize={HEADER};collapsible=0;'
                f'horizontal={0 if horiz else 1};')
    t = s["node"]["type"]
    base = "html=1;whiteSpace=wrap;"
    if t in EVENT_TYPES:
        shape = "ellipse;"
        if t in ("intermediateCatchEvent", "intermediateThrowEvent", "boundaryEvent"):
            shape = "shape=doubleEllipse;perimeter=ellipsePerimeter;"
        width = "strokeWidth=3;" if t == "endEvent" else ""
        return shape + base + width + "verticalLabelPosition=bottom;verticalAlign=top;"
    if t in GATEWAY_TYPES:
        return "rhombus;" + base + "verticalLabelPosition=top;verticalAlign=bottom;"
    width = "strokeWidth=3;" if t == "callActivity" else ""
    return "rounded=1;" + base + width


def to_drawio(layout):
    by_id = {s["id"]: s for s in layout.shapes}
    label = lambda v: esc(esc(v))   # value được đọc như HTML (html=1)
    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
    for s in layout.shapes:
        parent = by_id.get(s["parent"])
        x = s["x"] - (parent["x"] if parent else 0)
        y = s["y"] - (parent["y"] if parent else 0)
        cells.append(
            f'<mxCell id="{s["id"]}" value="{label(s["name"])}" '
            f'style="{drawio_style(s, layout.horiz)}" vertex="1" parent="{s["parent"] or 1}">'
            f'<mxGeometry x="{x}" y="{y}" width="{s["w"]}" height="{s["h"]}" as="geometry"/></mxCell>')
        if s["kind"] == "node":
            n = s["node"]
            mark = (EVENT_MARKS.get(n.get("event")) if n["type"] in EVENT_TYPES
                    else GATEWAY_MARKS.get(n["type"]))
            if mark:
                cells.append(
                    f'<mxCell id="{s["id"]}__mark" value="{mark}" '
                    'style="text;html=1;align=center;verticalAlign=middle;fontSize=18;'
                    f'connectable=0;" vertex="1" parent="{s["id"]}">'
                    f'<mxGeometry width="{s["w"]}" height="{s["h"]}" as="geometry"/></mxCell>')
    for e in layout.edges:
        style = "html=1;rounded=0;"
        for end, key, pt in (("exit", "src", e["pts"][0]), ("entry", "tgt", e["pts"][-1])):
            s = by_id[e[key]]
            style += (f'{end}X={(pt[0] - s["x"]) / s["w"]:.3f};'
                      f'{end}Y={(pt[1] - s["y"]) / s["h"]:.3f};{end}Perimeter=0;')
        style += ("dashed=1;startArrow=oval;startFill=0;endArrow=block;endFill=0;"
                  if e["kind"] == "msg" else "endArrow=block;endFill=1;")
        points = "".join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in e["pts"][1:-1])
        cells.append(
            f'<mxCell id="{e["id"]}" value="{label(e["name"])}" style="{style}" edge="1" '
            f'parent="1" source="{e["src"]}" target="{e["tgt"]}">'
            f'<mxGeometry relative="1" as="geometry"><Array as="points">{points}</Array>'
            '</mxGeometry></mxCell>')
    return ('<mxfile host="app.diagrams.net"><diagram id="bpmn-1" name="BPMN">'
            '<mxGraphModel grid="1" gridSize="10" page="0"><root>'
            + "".join(cells) +
            '</root></mxGraphModel></diagram></mxfile>\n')


# ---------- SVG preview ----------
def wrap(text, limit=15):
    lines = [""]
    for word in str(text).split():
        if lines[-1] and len(lines[-1]) + 1 + len(word) > limit:
            lines.append(word)
        else:
            lines[-1] = f"{lines[-1]} {word}".strip()
    return lines


def svg_text(x, y, lines, extra=""):
    top = y - (len(lines) - 1) * 7
    return "".join(f'<text x="{x}" y="{top + i * 14 + 4}" text-anchor="middle"{extra}>{esc(l)}</text>'
                   for i, l in enumerate(lines))


def to_svg(layout):
    width = max(s["x"] + s["w"] for s in layout.shapes) + 2 * ORIGIN
    height = max(s["y"] + s["h"] for s in layout.shapes) + 2 * ORIGIN
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="0 0 {width} {height}" font-family="Arial" font-size="12">',
           '<defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="4" '
           'orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#333"/></marker>'
           '<marker id="open" markerWidth="10" markerHeight="10" refX="8" refY="4" '
           'orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#fff" stroke="#333"/></marker></defs>',
           '<rect width="100%" height="100%" fill="#fff"/>']
    for s in layout.shapes:
        x, y, w, h = s["x"], s["y"], s["w"], s["h"]
        cx, cy = x + w / 2, y + h / 2
        if s["kind"] != "node":
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#333"/>')
            if layout.horiz:
                tx = x + HEADER / 2
                out.append(svg_text(tx, cy, [s["name"]], f' transform="rotate(-90 {tx} {cy})"'))
            else:
                out.append(svg_text(cx, y + HEADER / 2, [s["name"]]))
            continue
        n = s["node"]
        t = n["type"]
        if t in EVENT_TYPES:
            sw = 3 if t == "endEvent" else 1
            out.append(f'<circle cx="{cx}" cy="{cy}" r="{w / 2}" fill="#fff" stroke="#333" stroke-width="{sw}"/>')
            if t in ("intermediateCatchEvent", "intermediateThrowEvent", "boundaryEvent"):
                out.append(f'<circle cx="{cx}" cy="{cy}" r="{w / 2 - 3}" fill="none" stroke="#333"/>')
            if n.get("event") in EVENT_MARKS:
                out.append(svg_text(cx, cy, [EVENT_MARKS[n["event"]]], ' font-size="16"'))
            lines = wrap(s["name"], 18)
            out.append(svg_text(cx, y + h + 8 + len(lines) * 7, lines))
        elif t in GATEWAY_TYPES:
            out.append(f'<polygon points="{cx},{y} {x + w},{cy} {cx},{y + h} {x},{cy}" fill="#fff" stroke="#333"/>')
            out.append(svg_text(cx, cy, [GATEWAY_MARKS[t]], ' font-size="20"'))
            lines = wrap(s["name"], 18)
            out.append(svg_text(cx, y - 4 - len(lines) * 7, lines))
        else:
            sw = 3 if t == "callActivity" else 1
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="#333" stroke-width="{sw}"/>')
            out.append(svg_text(cx, cy, wrap(s["name"])))
    for e in layout.edges:
        pts = " ".join(f"{x},{y}" for x, y in e["pts"])
        style = ('stroke-dasharray="6 4" marker-end="url(#open)"' if e["kind"] == "msg"
                 else 'marker-end="url(#arrow)"')
        out.append(f'<polyline points="{pts}" fill="none" stroke="#333" {style}/>')
        if e["name"]:
            # nhãn đặt ở đoạn dài nhất để tránh đè lên node
            (x1, y1), (x2, y2) = max(zip(e["pts"], e["pts"][1:]),
                                     key=lambda s: abs(s[0][0] - s[1][0]) + abs(s[0][1] - s[1][1]))
            out.append(svg_text((x1 + x2) / 2, (y1 + y2) / 2 - 8, [e["name"]],
                                ' stroke="#fff" stroke-width="3" paint-order="stroke"'))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Sinh sơ đồ BPMN từ spec JSON.")
    ap.add_argument("spec")
    ap.add_argument("out")
    ap.add_argument("--flavor", choices=["omg", "camunda"], default="omg")
    ap.add_argument("--orientation", choices=["horizontal", "vertical"],
                    help="ghi đè trường 'orientation' trong spec")
    ap.add_argument("--format", choices=["bpmn", "drawio", "svg"], default="bpmn")
    ap.add_argument("--no-message-flows", action="store_true")
    args = ap.parse_args()

    with open(args.spec, encoding="utf-8-sig") as f:
        spec = json.load(f)
    try:
        validate(spec)
    except SpecError as err:
        sys.stderr.buffer.write(f"Spec lỗi:\n{err}\n".encode("utf-8"))
        sys.exit(1)
    orientation = args.orientation or spec.get("orientation", "horizontal")
    layout = Layout(spec, orientation, not args.no_message_flows)

    if args.format == "drawio":
        out = to_drawio(layout)
    elif args.format == "svg":
        out = to_svg(layout)
    else:
        out = to_bpmn(spec, layout, args.flavor)

    with open(args.out, "w", encoding="utf-8") as f:
        f.write(out)
    print(f"Wrote {args.out} ({args.format}, {args.flavor}, {orientation})")


if __name__ == "__main__":
    main()
