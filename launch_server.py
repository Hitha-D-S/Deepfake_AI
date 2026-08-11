"""
DeepShield AI - Standalone Server Launcher
Starts Flask backend + localtunnel in independent subprocesses.
"""
import subprocess
import os
import time
import threading
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
BACKEND = os.path.join(ROOT, "backend")
VENV_PYTHON = os.path.join(BACKEND, ".venv", "Scripts", "python.exe")


def get_public_ip():
    try:
        return urllib.request.urlopen("https://api.ipify.org", timeout=5).read().decode()
    except Exception:
        return "unknown"


def get_local_ip():
    import socket
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "localhost"


def read_tunnel_url(proc, result):
    """Read tunnel stdout in a thread to avoid blocking forever."""
    try:
        for line in iter(proc.stdout.readline, b""):
            decoded = line.decode().strip()
            if "your url is:" in decoded.lower():
                result["url"] = decoded.split("your url is:")[-1].strip()
                break
    except Exception:
        pass


def main():
    print("\n" + "=" * 60)
    print("  DeepShield AI - Public Server Launcher")
    print("=" * 60 + "\n")

    # Get IPs
    print("[1/3] Fetching network info...")
    public_ip = get_public_ip()
    local_ip = get_local_ip()
    print(f"      Public IP: {public_ip}")
    print(f"      Local  IP: {local_ip}")

    # Start Flask backend
    print("\n[2/3] Starting Flask backend on port 5000...")
    env = os.environ.copy()
    env["FLASK_DEBUG"] = "0"
    backend_proc = subprocess.Popen(
        [VENV_PYTHON, "run.py"],
        cwd=BACKEND,
        env=env,
        creationflags=subprocess.CREATE_NEW_PROCESS_GROUP,
    )
    print(f"      Backend PID: {backend_proc.pid}")
    time.sleep(4)

    if backend_proc.poll() is not None:
        print("      ERROR: Backend failed to start!")
        input("\nPress Enter to exit...")
        return

    print("      Backend is running!")

    # Start localtunnel
    print("\n[3/3] Starting public internet tunnel...")
    tunnel_proc = subprocess.Popen(
        "npx -y localtunnel --port 5000",
        shell=True,
        creationflags=subprocess.CREATE_NEW_PROCESS_GROUP,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )

    # Read tunnel URL in a background thread with timeout
    tunnel_result = {"url": None}
    reader_thread = threading.Thread(target=read_tunnel_url, args=(tunnel_proc, tunnel_result), daemon=True)
    reader_thread.start()
    reader_thread.join(timeout=30)  # Wait up to 30 seconds for URL

    tunnel_url = tunnel_result["url"] or "Check 'DeepShield Public Tunnel' window"
    print(f"      Tunnel URL: {tunnel_url}")

    # Print summary
    print("\n" + "=" * 60)
    print()
    print("  DeepShield AI is LIVE!")
    print()
    print("  1. LOCAL (this PC only):")
    print("     http://localhost:5000")
    print()
    print(f"  2. SAME WIFI (devices on your network):")
    print(f"     http://{local_ip}:5000")
    print()
    print(f"  3. PUBLIC LINK (anyone, any WiFi, anywhere):")
    print(f"     {tunnel_url}")
    print()
    print(f"     First-time visitors enter this password:")
    print(f"     {public_ip}")
    print()
    print("=" * 60)
    print()
    print("  Keep this window open! Servers will run independently")
    print("  of Antigravity IDE. Close this window to stop servers.")
    print()
    print("=" * 60)

    # Open browser
    try:
        os.startfile("http://localhost:5000")
    except Exception:
        pass

    # Keep running and monitor
    try:
        while True:
            if backend_proc.poll() is not None:
                print("\n[!] Backend stopped. Restarting...")
                backend_proc = subprocess.Popen(
                    [VENV_PYTHON, "run.py"],
                    cwd=BACKEND,
                    env=env,
                    creationflags=subprocess.CREATE_NEW_PROCESS_GROUP,
                )
                print(f"    Restarted with PID: {backend_proc.pid}")
            time.sleep(5)
    except KeyboardInterrupt:
        print("\n\nShutting down...")
        try:
            backend_proc.terminate()
        except Exception:
            pass
        try:
            tunnel_proc.terminate()
        except Exception:
            pass
        print("All servers stopped. Goodbye!")


if __name__ == "__main__":
    main()
