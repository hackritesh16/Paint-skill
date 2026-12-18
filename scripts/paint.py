"""Local native Paint stroke runner. No remote control or model APIs."""
import argparse
import ctypes
import json
import os
from pathlib import Path
import sys
import time

CAL = Path.home() / ".paint-skill-calibration.json"

def validate(data):
    if not isinstance(data, dict) or set(data) != {"actions"}:
        raise ValueError("Expected actions object")
    actions = data["actions"]
    if not isinstance(actions, list) or not 1 <= len(actions) <= 2000:
        raise ValueError("Expected 1–2000 actions")
    count = 0
    for a in actions:
        if not isinstance(a, dict) or set(a) != {"op", "points"}:
            raise ValueError("Each action needs op and points")
        op, pts = a["op"], a["points"]
        if op not in ("stroke", "drag", "click") or not isinstance(pts, list):
            raise ValueError("Unknown operation or invalid points")
        if not pts or (op == "click" and len(pts) != 1) or (op == "drag" and len(pts) != 2):
            raise ValueError("Invalid number of points")
        count += len(pts)
        if count > 20000:
            raise ValueError("Too many points")
        for p in pts:
            if not isinstance(p, list) or len(p) != 2 or any(
                type(v) not in (int, float) or not 0 <= v <= 1 for v in p
            ):
                raise ValueError("Expected finite normalized x,y coordinates")
    return actions

def desktop():
    if os.name != "nt":
        raise RuntimeError("Interactive Windows desktop required")
    from ctypes import wintypes as w
    u, k = ctypes.windll.user32, ctypes.windll.kernel32
    try:
        u.SetProcessDPIAware()
    except Exception:
        pass
    u.GetForegroundWindow.restype = w.HWND
    k.OpenProcess.restype = w.HANDLE
    import pyautogui as pg
    pg.FAILSAFE = True
    pg.PAUSE = 0.02
    def window():
        h = u.GetForegroundWindow()
        rect = w.RECT()
        if not h or not u.GetWindowRect(w.HWND(h), ctypes.byref(rect)):
            raise RuntimeError("No foreground window")
        pid = w.DWORD()
        u.GetWindowThreadProcessId(w.HWND(h), ctypes.byref(pid))
        handle = k.OpenProcess(0x1000, False, pid.value)
        if not handle:
            raise RuntimeError("Cannot identify foreground process")
        try:
            buf = ctypes.create_unicode_buffer(32768)
            n = w.DWORD(len(buf))
            if not k.QueryFullProcessImageNameW(w.HANDLE(handle), 0, buf, ctypes.byref(n)) or Path(buf.value).name.lower() != "mspaint.exe":
                raise RuntimeError("Foreground is not Microsoft Paint")
        finally:
            k.CloseHandle(w.HANDLE(handle))
        return {"hwnd": int(h), "pid": pid.value, "bounds": [rect.left, rect.top, rect.right, rect.bottom]}
    return pg, window

def countdown(message):
    print(message, flush=True)
    for i in range(5, 0, -1):
        print(i, flush=True)
        time.sleep(1)

def bounds(pg, c):
    x,y = c["a"]
    X,Y = c["b"]
    l,t,r,b = c["window"]["bounds"]
    sw,sh = pg.size()
    if not (max(1,l) <= x <= X < min(sw-1,r) and max(1,t) <= y <= Y < min(sh-1,b)):
        raise ValueError("Invalid canvas bounds")
    return x,y,X,Y

def calibrate(pg, window):
    countdown("Switch to Paint; point at upper-left INTERIOR of canvas")
    win = window()
    a = list(pg.position())
    countdown("Point at lower-right INTERIOR of the same canvas")
    b = list(pg.position())
    if window() != win:
        raise RuntimeError("Window changed")
    c = {"window": win, "a": a, "b": b}
    bounds(pg, c)
    CAL.write_text(json.dumps(c), encoding="utf-8")
    print("Calibrated:", a,b)

def run(pg, window, c, actions, *, canvas_size=None):
    x,y,X,Y = bounds(pg,c)
    if canvas_size is not None and (X-x+1, Y-y+1) != canvas_size:
        raise ValueError("Calibration must match the full manifest canvas at 1:1. Check zoom and recalibrate.")
    def guard(expected=None):
        if window() != c["window"]:
            raise RuntimeError("Paint focus or bounds changed")
        pg.failSafeCheck()
        if expected is not None and tuple(pg.position()) != expected:
            raise RuntimeError("Pointer moved unexpectedly. Inspect the last mark before resuming.")
    def pos(p):
        return round(x+p[0]*(X-x)), round(y+p[1]*(Y-y))
    guard()
    for a in actions:
        guard()
        pts = a["points"]
        cursor = pos(pts[0])
        pg.moveTo(*cursor)
        guard(cursor)
        if len(pts) == 1:
            pg.click()
            guard()
            continue
        try:
            pg.mouseDown()
            for p in pts[1:]:
                guard(cursor)
                cursor = pos(p)
                pg.moveTo(*cursor, duration=0.03)
        finally:
            ctypes.windll.user32.mouse_event(0x0004,0,0,0,0)
        guard(cursor)
    print("Batch executed. Visually inspect before continuing.")

def draw(actions, *, canvas_size=None):
    """Run one validated batch after the operator verifies the Paint controls."""
    pg, window = desktop()
    c = json.loads(CAL.read_text(encoding="utf-8"))
    countdown("Switch to calibrated Paint and verify canvas, layer, tool and color")
    run(pg, window, c, actions, canvas_size=canvas_size)

def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("calibrate")
    for cmd in ("validate", "draw"):
        sub.add_parser(cmd).add_argument("plan")
    sub.add_parser("screenshot").add_argument("output")
    args = p.parse_args()
    if args.cmd in ("validate", "draw"):
        actions = validate(json.loads(Path(args.plan).read_text(encoding="utf-8")))
        if args.cmd == "validate":
            print("Valid:", len(actions), "actions")
            return
        draw(actions)
        return
    pg, window = desktop()
    if args.cmd == "calibrate":
        calibrate(pg,window)
        return
    c = json.loads(CAL.read_text(encoding="utf-8"))
    countdown("Switch to calibrated Paint; verify canvas and tool")
    if window() != c["window"]:
        raise RuntimeError("Paint window changed; recalibrate")
    x,y,X,Y = bounds(pg,c)
    if Path(args.output).exists():
        raise FileExistsError("Screenshot path already exists")
    pg.screenshot(region=(x,y,X-x+1,Y-y+1)).save(args.output)

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("Error:", exc, file=sys.stderr)
        sys.exit(1)
