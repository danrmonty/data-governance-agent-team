"""Suggest the next bind question for one port. This program writes nothing and authorizes nothing."""

import argparse
import re
from pathlib import Path

import yaml

from rollout.catalog import filled

PORTS = Path(__file__).with_name("ports.yaml")
WORKSHEET = Path(__file__).with_name("bind.yaml")
SECRET = re.compile(r"(password\s*=|AKIA[0-9A-Z]{8,}|BEGIN PRIVATE|sk-[A-Za-z0-9]{8,})", re.I)
NONE = {"none", "no", "n"}
PLANNED = {"planned", "plan", "later"}
AVAILABLE = {"available", "now", "in use", "yes", "y"}


def load_ports() -> dict:
    data = yaml.safe_load(PORTS.read_text())
    ports = data.get("ports")
    if not isinstance(ports, dict) or not ports:
        raise ValueError("ports.yaml: expected a ports mapping")
    for name, port in ports.items():
        if not isinstance(port, dict):
            raise ValueError(f"{name}: expected a mapping")
        for key in ("job", "question", "verify", "gap", "readers", "forbidden"):
            if key not in port:
                raise ValueError(f"{name}: missing {key}")
        if not isinstance(port["readers"], list) or not port["readers"]:
            raise ValueError(f"{name}: readers must be a non-empty list")
    return ports


def _text(value) -> str:
    return value.strip().lower() if isinstance(value, str) else ""


def _answered(value) -> bool:
    """none is an answer on a bind pass. FILL, skip, and a blank are not."""
    if _text(value) in NONE:
        return True
    return filled(value)


def next_question(sheet: dict, ports: dict | None = None) -> str:
    ports = load_ports() if ports is None else ports
    port_name = sheet.get("port")
    if not filled(port_name) or _text(port_name) not in ports:
        names = ", ".join(ports)
        extra = ""
        if filled(port_name) and _text(port_name) not in ports:
            extra = " That name is not a port. Name the job, then the product."
        return (
            "Which job is this pass binding? Name one port: "
            + names
            + ". One pass binds one port."
            + extra
        )
    port = ports[_text(port_name)]
    service = sheet.get("service")
    service_text = _text(service)
    if isinstance(service, str) and SECRET.search(service):
        return "The product is a name, not a credential."
    if not _answered(service):
        return (
            port["question"]
            + " A product name is not evidence. Say none if this environment has no such product."
        )
    if service_text in NONE or service_text.startswith("secret://"):
        if service_text.startswith("secret://"):
            return "Name the product. A handle is not the product name."
        return (
            f"Record {port_name}: none. No tool is added for this port. "
            "Independent work continues."
        )
    availability = _text(sheet.get("availability"))
    if availability not in PLANNED | AVAILABLE | NONE:
        return (
            f"Is {service} available in this environment now, or planned? "
            "A plan is not availability."
        )
    if availability in NONE:
        return (
            f"Record {port_name}: none. No tool is added for this port. "
            "Independent work continues."
        )
    if availability in PLANNED:
        return (
            f"Record {port_name}: planned://{service}. Hold the dependent tool. "
            f"{port['gap']} This repository does not install the product. "
            "Name the provider. A plan is not evidence."
        )
    handle = sheet.get("handle")
    if isinstance(handle, str) and SECRET.search(handle):
        return "A raw secret is not a handle. Use a secret:// handle."
    if not _answered(handle) or not (isinstance(handle, str) and handle.startswith("secret://")):
        extra = ""
        if filled(handle):
            extra = " Use a secret:// handle."
        return f"What secret:// handle names {service} for {port_name} in this environment?{extra}"
    if not filled(sheet.get("evidence")) or _text(sheet.get("evidence")) in NONE:
        return (
            port["verify"]
            + " Record the observation. A skipped trial is not evidence. "
            + port["forbidden"]
        )
    readers = ", ".join(port["readers"])
    return (
        f"{port_name} is recorded for {service}. A verified trial is not publication. "
        f"After the handoff review, a read-only tool named {port_name} may go to: {readers}. "
        "Live tools stay off until that review. The same product on another port is a new pass."
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Suggest the next bind question for one port.")
    parser.add_argument("--worksheet", type=Path, default=WORKSHEET)
    parser.add_argument("--list", action="store_true", help="Print port ids and jobs. Write nothing.")
    args = parser.parse_args()
    ports = load_ports()
    if args.list:
        for name, port in ports.items():
            print(f"{name}: {port['job']}")
        return 0
    data = yaml.safe_load(args.worksheet.read_text())
    if not isinstance(data, dict):
        raise ValueError(f"{args.worksheet}: expected a mapping")
    print(next_question(data, ports))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
