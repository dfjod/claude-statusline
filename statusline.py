#!/usr/bin/env python3
import json
import os
import subprocess
import sys

DIM = '\x1b[2m'
CYAN = '\x1b[36m'
ORANGE = '\x1b[38;5;208m'
YELLOW = '\x1b[33m'
RESET = '\x1b[0m'


def run(cmd):
    return subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()


def main():
    raw = sys.stdin.read()
    try:
        data = json.loads(raw)
    except Exception:
        return

    try:
        segments = []

        workspace = data.get('workspace') or {}
        cwd = workspace.get('current_dir') or data.get('cwd') or os.getcwd()
        segments.append(os.path.basename(cwd))

        try:
            branch = run(['git', 'branch', '--show-current'])
            if branch:
                dirty_lines = run(['git', 'status', '--porcelain'])
                dirty_count = len([l for l in dirty_lines.split('\n') if l])
                dirty = f' {ORANGE}*{dirty_count}{RESET}' if dirty_count > 0 else ''
                segments.append(f'{CYAN}{branch}{RESET}{dirty}')
        except Exception:
            pass

        model = (data.get('model') or {}).get('display_name')
        if model:
            segments.append(model)

        ctx_pct = (data.get('context_window') or {}).get('used_percentage')
        if ctx_pct is not None:
            segments.append(f'ctx:{round(ctx_pct)}%')

        cost_info = data.get('cost') or {}
        cost = cost_info.get('total_cost_usd') or 0
        duration_ms = cost_info.get('total_duration_ms') or 0
        mins = int(duration_ms // 60000)
        segments.append(f'${cost:.2f} {mins}m')

        rate_limits = data.get('rate_limits') or {}
        five_h = (rate_limits.get('five_hour') or {}).get('used_percentage')
        week = (rate_limits.get('seven_day') or {}).get('used_percentage')
        rate_parts = []
        if five_h is not None:
            rate_parts.append(f'5h:{round(five_h)}%')
        if week is not None:
            rate_parts.append(f'7d:{round(week)}%')
        if rate_parts:
            segments.append(f'{YELLOW}{" ".join(rate_parts)}{RESET}')

        sys.stdout.write(f' {DIM}|{RESET} '.join(segments))
    except Exception:
        # Silent fail - don't break statusline on parse errors
        pass


if __name__ == '__main__':
    main()
