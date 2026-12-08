import argparse
import getpass
import json
import sys
from .engine import Engine
from .storage import ReportStore

def main():
    engine = Engine()
    p = argparse.ArgumentParser(description="GHOSTBYTE — Beyond the Visible")
    p.add_argument("module", nargs="?", default="menu", choices=["menu","modules","history",*engine.names()])
    p.add_argument("value", nargs="?")
    p.add_argument("--save", metavar="DATABASE", help="Opt in to storing results locally; never use for sensitive data")
    a = p.parse_args()
    if a.module == "modules":
        print("\n".join(engine.names()))
        return
    if a.module == "history":
        if not a.value: p.error("Specify database path")
        print(json.dumps(ReportStore(a.value).list(), indent=2))
        return
    def execute(name, value=None):
        if name == "ghostpass":
            if value is not None or a.save: raise ValueError("Password assessments require hidden input and cannot be saved")
            if not sys.stdin.isatty(): raise ValueError("Password prompt requires a terminal")
            value = getpass.getpass("Password: ")
        elif value is None:
            value = "" if name == "ghostaudit" else input("Input: ")
        result = engine.execute(name, value)
        print(json.dumps(result, indent=2))
        if a.save: ReportStore(a.save).save(name, result)
    try:
        if a.module != "menu":
            execute(a.module, a.value)
            return
        names = engine.names()
        while True:
            print("\nGHOSTBYTE — Beyond the Visible")
            for i, name in enumerate(names, 1): print(f"{i:2}. {name}")
            choice = input("Select module (0 to exit): ")
            if choice == "0": return
            try:
                index = int(choice)
                if not 1 <= index <= len(names): raise ValueError("Invalid selection")
                execute(names[index-1])
            except (ValueError, OSError) as exc: print(f"Error: {type(exc).__name__}")
    except (ValueError, OSError) as exc:
        p.exit(1, f"Error: {type(exc).__name__}\n")
    except (EOFError, KeyboardInterrupt):
        return
