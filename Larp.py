#ultimate larp shit mady by Hexiik
#if you couldnt guess this doesnt do shit im just learing python m8

#pass is larp by default if u cant read

from textual.app import App, ComposeResult
from textual.widgets import Static, Input
from textual.containers import Horizontal, Vertical, Center
import platform, socket, time, sys, psutil, random

PASSWORD = "larp"


class AthenaUI(App):
    CSS = """
    Screen { background: #101010; color: #c6f1ff; }

    Static {
        background: #101010;
        color: #c6f1ff;
        padding: 1;
    }

    Input {
        background: #101010;
        color: #c6f1ff;
        border: round #c6f1ff;
        padding: 0 1;
    }

    #boot_box, #login_box {
        width: 86;
        height: 22;
        border: round #c6f1ff;
        padding: 1;
    }

    #main { height: 1fr; }
    #left, #right { width: 27%; }

    #center {
        width: 46%;
        padding-left: 1;
        padding-right: 1;
    }

    #left Static,
    #right Static {
        border-bottom: solid #4f6a73;
    }

    #title {
        content-align: center middle;
        text-style: bold;
    }

    #output {
        height: 72%;
        border: round #c6f1ff;
    }

    #matrix { height: 1fr; }
    #cmd { margin-top: 1; }
    """

    def __init__(self):
        super().__init__()
        self.stage = "boot"
        self.boot_index = 0
        self.boot_lines = []
        self.command_log = []
        self.spinner = 0
        self.scan_pos = 0
        self.fake_feed = []
        self.terminal_text = "LARP READY FOR THE STREETS\nType 'help' to begin."

    def compose(self) -> ComposeResult:
        if self.stage == "boot":
            with Center():
                with Vertical(id="boot_box"):
                    yield Static("LARP OS", id="title")
                    yield Static("Preparing secure interface...", id="boot_output")

        elif self.stage == "login":
            with Center():
                with Vertical(id="login_box"):
                    yield Static("ADMIN LOGIN", id="title")
                    yield Input(placeholder="Enter password", password=True, id="password")
                    yield Static("Authentication required", id="status")

        else:
            with Horizontal(id="main"):
                with Vertical(id="left"):
                    yield Static("HOST STATUS\n\nLoading...", id="system")
                    yield Static("NODE HARDWARE\n\nLoading...", id="hardware")
                    yield Static(
                        "COMMANDS\n\n"
                        "help\n"
                        "time\n"
                        "sys\n"
                        "ip\n"
                        "scan\n"
                        "ping\n"
                        "ports\n"
                        "net\n"
                        "processes\n"
                        "disk\n"
                        "clear\n"
                        "exit"
                    )
                    yield Static("MATRIX STREAM\n\nLoading...", id="matrix")

                with Vertical(id="center"):
                    yield Static("LARPING CONSOLE", id="title")
                    yield Static(self.terminal_text, id="output")
                    yield Input(placeholder="Type command...", id="cmd")

                with Vertical(id="right"):
                    yield Static("LINK STATUS\n\nLoading...", id="network")
                    yield Static("ACTIVITY\n\nLoading...", id="activity")
                    yield Static("LARPING CORE\n\nLoading core...", id="core")
                    yield Static("OPSEC FEED\n\nLoading...", id="feed")
                    yield Static("LARP GRID\n\nLoading...", id="grid")
                    yield Static("LOG\n\nSession started", id="logbox")

    def on_mount(self):
        self.set_interval(0.25, self.animate)
        self.set_interval(1, self.update_panels)

    def append_output(self, text):
        self.terminal_text += "\n\n" + text
        self.query_one("#output", Static).update(self.terminal_text)

    def animate(self):
        if self.stage == "boot":
            boot_sequence = [
                "Loading Larp kernel",
                "Larping just a tech",
                "Checking local environment",
                "Mounting cyber modules",
                "Opening larp admin",
            ]

            if self.boot_index < len(boot_sequence):
                self.boot_lines.append("› " + boot_sequence[self.boot_index])
                self.boot_index += 1
                self.query_one("#boot_output", Static).update(
                    "\n".join(self.boot_lines)
                    + "\n\nStatus: syncing"
                    + "." * (self.boot_index % 4)
                )
            else:
                self.stage = "login"
                self.refresh(recompose=True)

        elif self.stage == "main":
            self.spinner = (self.spinner + 1) % 4
            self.scan_pos = (self.scan_pos + 1) % 24

            bar = ["─"] * 24
            bar[self.scan_pos] = "●"

            faces = [
                "╭────────────────╮\n│    ◉     ◉     │\n│       ▲        │\n│    ╲_____/     │\n╰────────────────╯",
                "╭────────────────╮\n│    ◎     ◎     │\n│       ▲        │\n│    ╲_____/     │\n╰────────────────╯",
                "╭────────────────╮\n│    ◉     ◉     │\n│       ▲        │\n│    ╲_____/     │\n╰────────────────╯",
                "╭────────────────╮\n│    -     -     │\n│       ▲        │\n│    ╲_____/     │\n╰────────────────╯",
            ]

            self.query_one("#core", Static).update(
                "NEURAL CORE\n\n"
                + faces[self.spinner]
                + "\n\n"
                + f"Threat Level: {'LOW' if self.spinner < 2 else 'TRACE'}\n"
                + f"Neural Sync: {96 + self.spinner}%\n"
                + "OpSec: ACTIVE"
            )

            matrix_lines = [
                "".join(random.choice("01░▒▓") for _ in range(28))
                for _ in range(10)
            ]

            self.query_one("#matrix", Static).update(
                "LARP SHIT\n\n" + "\n".join(matrix_lines)
            )

            self.query_one("#activity", Static).update(
                "ACTIVITY\n\n"
                f"Signal  {''.join(bar)}\n"
                f"Pulse   {'◐◓◑◒'[self.spinner]}\n"
                f"State   stable\n"
                f"Trace   {'|/-\\'[self.spinner]}"
            )

            grid_chars = ["□", "◇", "◆", "■"]
            grid = []

            for y in range(6):
                row = ""
                for x in range(12):
                    if (x + y + self.spinner) % 5 == 0:
                        row += grid_chars[self.spinner]
                    else:
                        row += "·"
                grid.append(row)

            self.query_one("#grid", Static).update(
                "HEXIIK GRID\n\n"
                + "\n".join(grid)
                + "\n\nFirewall: ACTIVE\n"
                + f"Trace: {self.scan_pos:02d}%"
            )

            packets = [
                "RX  local-node   0042 bytes",
                "TX  router-link  0096 bytes",
                "RX  auth-layer   0128 bytes",
                "TX  secure-shell 0032 bytes",
                "SCAN port-map    clean",
                "SYNC core-node   stable",
            ]

            self.fake_feed.append(random.choice(packets))
            self.query_one("#feed", Static).update(
                "SECURITY FEED\n\n" + "\n".join(self.fake_feed[-6:])
            )

    def update_panels(self):
        if self.stage != "main":
            return

        cpu = psutil.cpu_percent()
        ram = psutil.virtual_memory()
        disk = psutil.disk_usage("/")
        hostname = socket.gethostname()

        try:
            ip = socket.gethostbyname(hostname)
        except:
            ip = "Unknown"

        self.query_one("#system", Static).update(
            f"LARP STATUS\n\n"
            f"Time     {time.strftime('%H:%M:%S')}\n"
            f"CPU      {cpu}%\n"
            f"Memory   {ram.percent}%\n"
            f"Disk     {disk.percent}%"
        )

        self.query_one("#hardware", Static).update(
            f"NODE HARDWARE\n\n"
            f"OS       {platform.system()}\n"
            f"Release  {platform.release()}\n"
            f"Machine  {platform.machine()}\n"
            f"Python   {sys.version.split()[0]}"
        )

        self.query_one("#network", Static).update(
            f"LINK STATUS\n\n"
            f"Host     {hostname}\n"
            f"IP       {ip}\n"
            f"Status   online\n"
            f"Tunnel   local"
        )

        self.query_one("#logbox", Static).update(
            "LOG\n\n"
            + ("\n".join(self.command_log[-7:]) if self.command_log else "Session started")
        )

    def on_input_submitted(self, event):
        if self.stage == "login":
            if event.value == PASSWORD:
                self.stage = "main"
                self.refresh(recompose=True)
            else:
                self.query_one("#status", Static).update("Access denied")
            return

        cmd = event.value.strip().lower()
        event.input.value = ""
        self.command_log.append("› " + cmd)

        if cmd == "help":
            self.append_output(
                "Available commands:\n"
                "help        show commands\n"
                "time        show time/date\n"
                "sys         show system details\n"
                "ip          show local host\n"
                "scan        fake security scan\n"
                "ping        show fake latency test\n"
                "ports       list local open ports\n"
                "net         network stats\n"
                "processes   list running processes\n"
                "disk        disk usage\n"
                "clear       clear output\n"
                "exit        return to terminal"
            )

        elif cmd == "time":
            self.append_output(time.strftime("Time: %H:%M:%S\nDate: %Y-%m-%d"))

        elif cmd == "sys":
            self.append_output(
                f"System: {platform.system()}\n"
                f"Release: {platform.release()}\n"
                f"Machine: {platform.machine()}\n"
                f"Python: {sys.version}"
            )

        elif cmd == "ip":
            self.append_output(f"Hostname: {socket.gethostname()}")

        elif cmd == "scan":
            self.append_output(
                "Opsec scan complete.\n"
                "Larpwall       OK\n"
                "Local ports    OK\n"
                "Larp sync      OK\n"
                "Threats        0\n"
                "Status         secure"
            )

        elif cmd == "ping":
            self.append_output(
                "PING TEST\n\n"
                "Gateway:     4ms\n"
                "Cloud Node:  67ms\n"
                "Larp Relay:  320ms\n"
                "Status: STABLE"
            )

        elif cmd == "disk":
            usage = psutil.disk_usage("/")
            self.append_output(
                "DISK ANALYSIS\n\n"
                f"Total: {usage.total // (1024**3)} GB\n"
                f"Used : {usage.used // (1024**3)} GB\n"
                f"Free : {usage.free // (1024**3)} GB\n"
                f"Usage: {usage.percent}%"
            )

        elif cmd == "processes":
            processes = []
            for proc in psutil.process_iter(["name"]):
                try:
                    processes.append(proc.info["name"])
                except:
                    pass

            processes = list(dict.fromkeys(processes))[:15]
            self.append_output("ACTIVE PROCESSES\n\n" + "\n".join(processes))

        elif cmd == "net":
            net = psutil.net_io_counters()
            self.append_output(
                "NETWORK STATISTICS\n\n"
                f"Sent:         {net.bytes_sent // 1024} KB\n"
                f"Received:     {net.bytes_recv // 1024} KB\n"
                f"Packets Sent: {net.packets_sent}\n"
                f"Packets Recv: {net.packets_recv}"
            )

        elif cmd == "ports":
            ports = []
            try:
                connections = psutil.net_connections()
                for conn in connections:
                    if conn.laddr:
                        ports.append(str(conn.laddr.port))
            except:
                ports.append("Permission denied. Try running with sudo.")

            ports = list(dict.fromkeys(ports))[:20]
            self.append_output("OPEN LOCAL PORTS\n\n" + "\n".join(ports))

        elif cmd == "clear":
            self.terminal_text = ""
            self.query_one("#output", Static).update("")

        elif cmd in ["exit", "terminal"]:
            self.exit()

        else:
            self.append_output(f"Unknown command: {cmd}\nType 'help'.")


app = AthenaUI()
app.run()
