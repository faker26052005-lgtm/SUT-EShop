#!/usr/bin/env python3
"""Generate quoted CSVs and 4 JMeter (.jmx) plans from an endpoint group JSON spec."""

import argparse
import csv
import datetime as dt
import json
from pathlib import Path
from xml.sax.saxutils import escape

PROFILES = {
    "standard": {
        "Load": {"groups": [("Load Thread Group", 40, 20, 120, 0, 500, 1000)], "listener": ("SummaryReport", "Summary Report")},
        "Stress": {
            "groups": [
                ("Step 1 - 50 Users (0s-120s)", 50, 5, 120, 0, 200, 300),
                ("Step 2 - +50 Users = 100 Total (30s-120s)", 50, 5, 90, 30, 200, 300),
                ("Step 3 - +100 Users = 200 Total (60s-120s)", 100, 5, 60, 60, 200, 300),
                ("Step 4 - +100 Users = 300 Total (90s-120s)", 100, 5, 30, 90, 200, 300),
            ],
            "listener": ("StatVisualizer", "Aggregate Report"),
        },
        "Spike": {
            "groups": [
                ("01 - Baseline and Recovery (0s-120s)", 20, 5, 120, 0, 500, 500),
                ("02 - Spike Burst (30s-60s)", 280, 3, 30, 30, 100, 200),
            ],
            "listener": ("ViewResultsFullVisualizer", "View Results Tree"),
        },
        "Endurance": {"groups": [("Endurance Thread Group (10 mins)", 160, 30, 600, 0, 300, 400)], "listener": ("SummaryReport", "Summary Report")},
    },
    "quick": {
        "Load": {"groups": [("Load Quick (32 Users, 20s)", 32, 5, 20, 0, 200, 300)], "listener": ("SummaryReport", "Summary Report")},
        "Stress": {
            "groups": [
                ("Step 1 - 40 Users (0s-40s)", 40, 2, 40, 0, 100, 200),
                ("Step 2 - +40 Users = 80 Total (10s-40s)", 40, 2, 30, 10, 100, 200),
                ("Step 3 - +80 Users = 160 Total (20s-40s)", 80, 2, 20, 20, 100, 200),
                ("Step 4 - +80 Users = 240 Total (30s-40s)", 80, 2, 10, 30, 100, 200),
            ],
            "listener": ("StatVisualizer", "Aggregate Report"),
        },
        "Spike": {
            "groups": [
                ("01 - Baseline and Recovery (0s-30s)", 16, 2, 30, 0, 200, 200),
                ("02 - Spike Burst (10s-20s)", 224, 2, 10, 10, 100, 100),
            ],
            "listener": ("ViewResultsFullVisualizer", "View Results Tree"),
        },
        "Endurance": {"groups": [("Endurance Quick (128 Users, 30s)", 128, 5, 30, 0, 200, 200)], "listener": ("SummaryReport", "Summary Report")},
    },
}


def build_sampler(step: dict) -> str:
    name = escape(step["name"])
    method = escape(step["method"])
    path = escape(step["path"])
    body = step.get("body")
    if body is not None:
        raw_json = escape(json.dumps(body, ensure_ascii=False) if isinstance(body, (dict, list)) else str(body))
        args_xml = f'''              <boolProp name="HTTPSampler.postBodyRaw">true</boolProp>
              <elementProp name="HTTPsampler.Arguments" elementType="Arguments">
                <collectionProp name="Arguments.arguments">
                  <elementProp name="" elementType="HTTPArgument">
                    <boolProp name="HTTPArgument.always_encode">false</boolProp>
                    <stringProp name="Argument.value">{raw_json}</stringProp>
                    <stringProp name="Argument.metadata">=</stringProp>
                  </elementProp>
                </collectionProp>
              </elementProp>'''
    else:
        args_xml = '''              <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
                <collectionProp name="Arguments.arguments"/>
              </elementProp>'''

    children = []
    if step.get("bearer_auth"):
        children.append('''              <HeaderManager guiclass="HeaderPanel" testclass="HeaderManager" testname="Bearer Auth Header" enabled="true">
                <collectionProp name="HeaderManager.headers">
                  <elementProp name="" elementType="Header">
                    <stringProp name="Header.name">Authorization</stringProp>
                    <stringProp name="Header.value">Bearer ${auth_token}</stringProp>
                  </elementProp>
                </collectionProp>
              </HeaderManager>
              <hashTree/>''')
    code = escape(str(step.get("assert_code", "200")))
    children.append(f'''              <ResponseAssertion guiclass="AssertionGui" testclass="ResponseAssertion" testname="Assert HTTP {code}" enabled="true">
                <collectionProp name="Asserion.test_strings">
                  <stringProp name="49586">{code}</stringProp>
                </collectionProp>
                <stringProp name="Assertion.test_field">Assertion.response_code</stringProp>
                <boolProp name="Assertion.assume_success">false</boolProp>
                <intProp name="Assertion.test_type">8</intProp>
              </ResponseAssertion>
              <hashTree/>''')
    if step.get("assert_body"):
        body_txt = escape(step["assert_body"])
        children.append(f'''              <ResponseAssertion guiclass="AssertionGui" testclass="ResponseAssertion" testname="Assert Body Substring" enabled="true">
                <collectionProp name="Asserion.test_strings">
                  <stringProp name="0">{body_txt}</stringProp>
                </collectionProp>
                <stringProp name="Assertion.test_field">Assertion.response_data</stringProp>
                <boolProp name="Assertion.assume_success">false</boolProp>
                <intProp name="Assertion.test_type">16</intProp>
              </ResponseAssertion>
              <hashTree/>''')
    sla = int(step.get("sla_ms", 2000))
    children.append(f'''              <DurationAssertion guiclass="DurationAssertionGui" testclass="DurationAssertion" testname="SLA &lt;= {sla}ms" enabled="true">
                <stringProp name="DurationAssertion.duration">{sla}</stringProp>
              </DurationAssertion>
              <hashTree/>''')
    if step.get("extract"):
        ext = step["extract"]
        children.append(f'''              <JSONPostProcessor guiclass="JSONPostProcessorGui" testclass="JSONPostProcessor" testname="Extract {escape(ext['var'])}" enabled="true">
                <stringProp name="JSONPostProcessor.referenceNames">{escape(ext['var'])}</stringProp>
                <stringProp name="JSONPostProcessor.jsonPathExprs">{escape(ext['jsonpath'])}</stringProp>
                <stringProp name="JSONPostProcessor.match_numbers">1</stringProp>
                <stringProp name="JSONPostProcessor.defaultValues">{escape(ext.get('default', 'NOT_FOUND'))}</stringProp>
              </JSONPostProcessor>
              <hashTree/>''')

    sampler = f'''            <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="{name}" enabled="true">
{args_xml}
              <stringProp name="HTTPSampler.path">{path}</stringProp>
              <stringProp name="HTTPSampler.method">{method}</stringProp>
              <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
              <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
            </HTTPSamplerProxy>
            <hashTree>
{chr(10).join(children)}
            </hashTree>'''
    if step.get("once_only"):
        sampler = f'''          <OnceOnlyController guiclass="OnceOnlyControllerGui" testclass="OnceOnlyController" testname="Once Only Auth" enabled="true"/>
          <hashTree>
{sampler}
          </hashTree>'''
    if step.get("guard_var"):
        gvar = escape(step["guard_var"])
        gbad = escape(step.get("guard_invalid", "NOT_FOUND"))
        sampler = f'''          <IfController guiclass="IfControllerPanel" testclass="IfController" testname="If {gvar} Valid" enabled="true">
            <stringProp name="IfController.condition">${{__jexl3(&quot;${{{gvar}}}&quot; != &quot;{gbad}&quot;)}}</stringProp>
            <boolProp name="IfController.evaluateAll">false</boolProp>
            <boolProp name="IfController.useExpression">true</boolProp>
          </IfController>
          <hashTree>
{sampler}
          </hashTree>'''
    return sampler


def build_jmx(spec: dict, scenario: str, cfg: dict, student_id: str) -> str:
    base = spec["base_url"]
    csv_xml = "\n".join(
        f'''      <CSVDataSet guiclass="TestBeanGUI" testclass="CSVDataSet" testname="{escape(c['name'])}" enabled="true">
        <stringProp name="filename">../data/{escape(c['filename'])}</stringProp>
        <stringProp name="fileEncoding">UTF-8</stringProp>
        <stringProp name="variableNames">{escape(','.join(c['variables']))}</stringProp>
        <boolProp name="ignoreFirstLine">true</boolProp>
        <stringProp name="delimiter">,</stringProp>
        <boolProp name="quotedData">true</boolProp>
        <boolProp name="recycle">true</boolProp>
        <boolProp name="stopThread">false</boolProp>
        <stringProp name="shareMode">shareMode.all</stringProp>
      </CSVDataSet>
      <hashTree/>'''
        for c in spec.get("csv_files", [])
    )
    tx_name = escape(spec.get("transaction_name", "E2E Workflow"))
    tx_sla = int(spec.get("transaction_sla_ms", 5000))
    samplers_xml = "\n".join(build_sampler(s) for s in spec["steps"])

    tgs_xml = []
    for gname, threads, ramp, dur, delay, t_off, t_rng in cfg["groups"]:
        tgs_xml.append(f'''      <ThreadGroup guiclass="ThreadGroupGui" testclass="ThreadGroup" testname="{escape(gname)}" enabled="true">
        <stringProp name="ThreadGroup.on_sample_error">continue</stringProp>
        <elementProp name="ThreadGroup.main_controller" elementType="LoopController" guiclass="LoopControlPanel" testclass="LoopController" testname="Loop Controller" enabled="true">
          <boolProp name="LoopController.continue_forever">false</boolProp>
          <intProp name="LoopController.loops">-1</intProp>
        </elementProp>
        <stringProp name="ThreadGroup.num_threads">{threads}</stringProp>
        <stringProp name="ThreadGroup.ramp_time">{ramp}</stringProp>
        <boolProp name="ThreadGroup.scheduler">true</boolProp>
        <stringProp name="ThreadGroup.duration">{dur}</stringProp>
        <stringProp name="ThreadGroup.delay">{delay}</stringProp>
        <boolProp name="ThreadGroup.same_user_on_next_iteration">true</boolProp>
      </ThreadGroup>
      <hashTree>
        <UniformRandomTimer guiclass="UniformRandomTimerGui" testclass="UniformRandomTimer" testname="Think Time" enabled="true">
          <stringProp name="ConstantTimer.delay">{t_off}</stringProp>
          <stringProp name="RandomTimer.range">{t_rng}</stringProp>
        </UniformRandomTimer>
        <hashTree/>
        <TransactionController guiclass="TransactionControllerGui" testclass="TransactionController" testname="{tx_name}" enabled="true">
          <boolProp name="TransactionController.includeTimers">false</boolProp>
          <boolProp name="TransactionController.parent">false</boolProp>
        </TransactionController>
        <hashTree>
          <DurationAssertion guiclass="DurationAssertionGui" testclass="DurationAssertion" testname="SLA &lt;= {tx_sla}ms" enabled="true">
            <stringProp name="DurationAssertion.duration">{tx_sla}</stringProp>
          </DurationAssertion>
          <hashTree/>
{samplers_xml}
        </hashTree>
      </hashTree>''')

    l_gui, l_name = cfg["listener"]
    jtl_name = f"../results/{student_id}_{scenario}_${{__time(yyyyMMdd_HHmmss)}}.jtl"
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<jmeterTestPlan version="1.2" properties="5.0" jmeter="5.6.3">
  <hashTree>
    <TestPlan guiclass="TestPlanGui" testclass="TestPlan" testname="{escape(scenario)} - {tx_name}" enabled="true">
      <stringProp name="TestPlan.comments">Generated by performance-testing Agent Skill</stringProp>
      <boolProp name="TestPlan.functional_mode">false</boolProp>
      <boolProp name="TestPlan.tearDown_on_shutdown">true</boolProp>
      <boolProp name="TestPlan.serialize_threadgroups">false</boolProp>
      <elementProp name="TestPlan.user_defined_variables" elementType="Arguments" guiclass="ArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
        <collectionProp name="Arguments.arguments"/>
      </elementProp>
      <stringProp name="TestPlan.user_define_classpath"></stringProp>
    </TestPlan>
    <hashTree>
{csv_xml}
      <ConfigTestElement guiclass="HttpDefaultsGui" testclass="ConfigTestElement" testname="HTTP Request Defaults" enabled="true">
        <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
          <collectionProp name="Arguments.arguments"/>
        </elementProp>
        <stringProp name="HTTPSampler.domain">{escape(base['domain'])}</stringProp>
        <stringProp name="HTTPSampler.port">{int(base['port'])}</stringProp>
        <stringProp name="HTTPSampler.protocol">{escape(base.get('protocol', 'http'))}</stringProp>
        <stringProp name="HTTPSampler.contentEncoding">UTF-8</stringProp>
        <stringProp name="HTTPSampler.path"></stringProp>
        <stringProp name="HTTPSampler.concurrentPool">6</stringProp>
        <stringProp name="HTTPSampler.connect_timeout">5000</stringProp>
        <stringProp name="HTTPSampler.response_timeout">15000</stringProp>
      </ConfigTestElement>
      <hashTree/>
      <HeaderManager guiclass="HeaderPanel" testclass="HeaderManager" testname="Default JSON Header" enabled="true">
        <collectionProp name="HeaderManager.headers">
          <elementProp name="" elementType="Header">
            <stringProp name="Header.name">Content-Type</stringProp>
            <stringProp name="Header.value">application/json</stringProp>
          </elementProp>
        </collectionProp>
      </HeaderManager>
      <hashTree/>
{chr(10).join(tgs_xml)}
      <ResultCollector guiclass="{l_gui}" testclass="ResultCollector" testname="{l_name}" enabled="true">
        <boolProp name="ResultCollector.error_logging">false</boolProp>
        <objProp>
          <name>saveConfig</name>
          <value class="SampleSaveConfiguration">
            <time>true</time><latency>true</latency><timestamp>true</timestamp><success>true</success>
            <label>true</label><code>true</code><message>true</message><threadName>true</threadName>
            <dataType>true</dataType><encoding>false</encoding><assertions>true</assertions><subresults>true</subresults>
            <responseData>false</responseData><samplerData>false</samplerData><xml>false</xml><fieldNames>true</fieldNames>
            <responseHeaders>false</responseHeaders><requestHeaders>false</requestHeaders><responseDataOnError>false</responseDataOnError>
            <saveAssertionResultsFailureMessage>true</saveAssertionResultsFailureMessage><assertionsResultsToSave>0</assertionsResultsToSave>
            <bytes>true</bytes><sentBytes>true</sentBytes><url>true</url><threadCounts>true</threadCounts>
            <idleTime>true</idleTime><connectTime>true</connectTime>
          </value>
        </objProp>
        <stringProp name="filename">{jtl_name}</stringProp>
      </ResultCollector>
      <hashTree/>
    </hashTree>
  </hashTree>
</jmeterTestPlan>
'''


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate CSVs and 4 JMeter test plans into an isolated suite folder.")
    parser.add_argument("--spec", required=True, help="Path to endpoint group JSON spec")
    parser.add_argument("--suite", required=True, help="Isolated suite name under tests/performance/skill-runs/<suite>")
    parser.add_argument("--student-id", default="23120183", help="Student ID prefix for JMX filenames")
    parser.add_argument("--profile", choices=["standard", "quick"], default="standard", help="Load profile")
    parser.add_argument("--base-dir", default="tests/performance/skill-runs", help="Base output directory")
    args = parser.parse_args()

    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    suite_dir = Path(args.base_dir) / args.suite
    data_dir, plans_dir, results_dir = suite_dir / "data", suite_dir / "plans", suite_dir / "results"
    for d in (data_dir, plans_dir, results_dir):
        d.mkdir(parents=True, exist_ok=True)

    for c in spec.get("csv_files", []):
        csv_path = data_dir / c["filename"]
        with csv_path.open("w", newline="", encoding="utf-8") as fh:
            writer = csv.writer(fh, quoting=csv.QUOTE_ALL)
            writer.writerow(c["variables"])
            writer.writerows(c["rows"])
        print(f"[CSV] {csv_path}")

    today = dt.date.today().strftime("%Y%m%d")
    for scenario, cfg in PROFILES[args.profile].items():
        jmx_path = plans_dir / f"{args.student_id}_{scenario}_{today}.jmx"
        jmx_path.write_text(build_jmx(spec, scenario, cfg, args.student_id), encoding="utf-8")
        print(f"[JMX] {jmx_path}")


if __name__ == "__main__":
    main()
