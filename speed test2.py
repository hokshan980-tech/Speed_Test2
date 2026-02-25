from rich import print
import speedtest

st = speedtest.Speedtest()
print("[bold green]Testing Internet Speed...[/bold green]")

download = st.download() / 1_000_000
upload = st.upload() / 1_000_000
ping = st.results.ping

print(f"[cyan]Download:[/] {download:.2f} Mbps")
print(f"[magenta]Upload:[/] {upload:.2f} Mbps")
print(f"[yellow]Ping:[/] {ping:.2f} ms")