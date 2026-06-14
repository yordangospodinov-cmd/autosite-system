from core.engine.autopilot import run_autopilot


if __name__ == "__main__":

    sites = [
        "site1-linux",
        "site2-docker",
        "site3-pi"
    ]

    print("[SYSTEM] Starting AUTOSITE engine...")

    run_autopilot(sites)
