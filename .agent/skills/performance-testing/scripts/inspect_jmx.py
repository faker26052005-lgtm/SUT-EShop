#!/usr/bin/env python3
"""Validate JMeter (.jmx) XML files and print a concise test-plan tree summary."""

import argparse
import xml.etree.ElementTree as ET
from pathlib import Path


def get_prop(elem, name: str) -> str:
    for child in elem:
        if child.attrib.get("name") == name:
            return child.text or ""
        if child.tag == "elementProp" and child.attrib.get("name") == "ThreadGroup.main_controller":
            for sub in child:
                if sub.attrib.get("name") == name:
                    return sub.text or ""
    return ""


def summarize_element(elem) -> str:
    tag = elem.tag
    name = elem.attrib.get("testname", "")
    if tag == "TestPlan":
        return f"[TestPlan] {name}"
    if tag == "CSVDataSet":
        return f"[CSV] {name} -> {get_prop(elem, 'filename')} (quoted={get_prop(elem, 'quotedData')})"
    if tag == "ConfigTestElement":
        return f"[Defaults] {get_prop(elem, 'HTTPSampler.protocol')}://{get_prop(elem, 'HTTPSampler.domain')}:{get_prop(elem, 'HTTPSampler.port')}"
    if tag == "ThreadGroup":
        mode = f"duration={get_prop(elem, 'ThreadGroup.duration')}s, delay={get_prop(elem, 'ThreadGroup.delay') or '0'}s" if get_prop(elem, "ThreadGroup.scheduler") == "true" else f"loops={get_prop(elem, 'LoopController.loops')}"
        return f"[ThreadGroup] {name} | threads={get_prop(elem, 'ThreadGroup.num_threads')}, ramp={get_prop(elem, 'ThreadGroup.ramp_time')}s, {mode}"
    if tag == "UniformRandomTimer":
        return f"[ThinkTime] {get_prop(elem, 'ConstantTimer.delay')}ms + 0..{get_prop(elem, 'RandomTimer.range')}ms"
    if tag == "HTTPSamplerProxy":
        return f"[HTTP] {get_prop(elem, 'HTTPSampler.method')} {get_prop(elem, 'HTTPSampler.path')} ({name})"
    if tag == "DurationAssertion":
        return f"[SLA] <= {get_prop(elem, 'DurationAssertion.duration')}ms"
    if tag == "ResultCollector":
        return f"[Listener] {name} ({elem.attrib.get('guiclass', '')}) -> {get_prop(elem, 'filename')}"
    return f"[{tag}] {name}"


def walk_hashtree(ht, indent: int = 0) -> None:
    children = list(ht)
    i = 0
    while i < len(children):
        print("  " * indent + "|-- " + summarize_element(children[i]))
        if i + 1 < len(children) and children[i + 1].tag == "hashTree":
            walk_hashtree(children[i + 1], indent + 1)
            i += 2
        else:
            i += 1


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate and summarize JMeter .jmx files.")
    parser.add_argument("plans_dir", help="Directory containing .jmx files")
    args = parser.parse_args()

    for jmx in sorted(Path(args.plans_dir).glob("*.jmx")):
        print("=" * 72)
        print(f"FILE: {jmx.name}")
        root = ET.parse(jmx).getroot()
        walk_hashtree(root.find("hashTree"))


if __name__ == "__main__":
    main()
