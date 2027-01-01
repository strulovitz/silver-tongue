"""Health words for the phone: battery, mains and heat."""

import subprocess

import psutil


def _gpu_temp():
    try:
        result = subprocess.run(
            ["nvidia-smi", "--query-gpu=temperature.gpu", "--format=csv,noheader,nounits"],
            capture_output=True, text=True, timeout=3,
        )
        value = result.stdout.strip().splitlines()[0].strip()
        return int(float(value))
    except Exception:
        return None


def _cpu_temp():
    try:
        temperatures = psutil.sensors_temperatures() or {}
        values = []
        for name in ("coretemp", "k10temp", "cpu_thermal", "acpitz"):
            for entry in temperatures.get(name, []):
                if entry.current is not None:
                    values.append(entry.current)
        if values:
            return max(values)
    except Exception:
        pass
    return None


def read_health(settings=None):
    if settings is None:
        from engine.common import load_settings
        settings = load_settings()
    warn = float(settings.get("BATTERY_WARN", 20))
    urgent = float(settings.get("BATTERY_URGENT", 10))
    hot_at = float(settings.get("GPU_TEMP_WARN", 85))
    battery = psutil.sensors_battery()
    percent = int(round(battery.percent)) if battery else None
    on_mains = bool(battery.power_plugged) if battery else None
    if percent is None:
        level = "ok"
    elif percent < urgent:
        level = "urgent"
    elif percent < warn:
        level = "low"
    else:
        level = "ok"
    gpu = _gpu_temp()
    cpu = _cpu_temp()
    hottest = max([value for value in (gpu, cpu) if value is not None], default=None)
    heat = "hot" if hottest is not None and hottest > hot_at else "ok"
    return {
        "battery": {"percent": percent, "on_mains": on_mains, "level": level},
        "heat": heat,
        "gpu_temp": gpu,
        "cpu_temp": cpu,
    }
