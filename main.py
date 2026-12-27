from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from services.project_service import ProjectService

console = Console()


def show_current_room(service):
    rid = service.explorer.current_room
    room = service.rooms[rid]
    neighbors = service.graph.neighbors(rid)
    neighbor_str = (
        ", ".join(f"[cyan]{n}[/cyan] ({service.rooms[n]['name']})" for n in neighbors)
        if neighbors
        else "[dim]Tidak ada lorong keluar[/dim]"
    )
    item_str = f"[yellow]{room['item']}[/yellow]" if room["item"] else "[dim]Tidak ada / sudah diambil[/dim]"
    flags = []
    if room["is_dead_end"]:
        flags.append("[red]JALAN BUNTU[/red]")
    if room["is_goal"]:
        flags.append("[bold gold1]RUANG TUJUAN (GOAL)[/bold gold1]")
    flag_str = " | ".join(flags) if flags else f"[white]{room['type']}[/white]"

    body = (
        f"[bold white]{room['description']}[/bold white]\n\n"
        f"ID Ruangan : [bold]{rid}[/bold] ({flag_str})\n"
        f"Harta      : {item_str}\n"
        f"Lorong ke  : {neighbor_str}"
    )
    console.print(Panel(body, title=f"[bold green]Lokasi: {room['name']}[/bold green]", border_style="green"))


def show_menu():
    table = Table(title="Menu Eksplorasi Piramida Misterius", border_style="blue")
    table.add_column("Opsi", style="bold cyan", justify="center")
    table.add_column("Aksi", style="white")

    table.add_row("1", "Lihat Ruangan & Lorong")
    table.add_row("2", "Berpindah ke Ruangan Lain")
    table.add_row("3", "Ambil Harta Karun")
    table.add_row("4", "Kembali 1 Langkah (Backtrack)")
    table.add_row("5", "Lihat Inventaris Harta")
    table.add_row("6", "Lihat Riwayat Perjalanan Aktual")
    table.add_row("7", "Cari Jalur Terpendek (BFS)")
    table.add_row("8", "Simulasi Eksplorasi Cabang (DFS)")
    table.add_row("9", "Lihat Peta / Semua Koneksi")
    table.add_row("0", "Keluar dari Permainan")

    console.print(table)
    return Prompt.ask("Pilih menu [0-9]", default="").strip()


def main():
    service = ProjectService("data/pyramid_map.json")
    console.print(
        Panel.fit(
            "[bold gold1]PETUALANGAN MENJELAJAHI PIRAMIDA MISTERIUS[/bold gold1]\n"
            "[white]Temukan Mahkota Firaun di Ruang Harta Utama (R9)![/white]",
            border_style="gold1",
        )
    )

    valid_choices = {"1", "2", "3", "4", "5", "6", "7", "8", "9", "0"}

    while True:
        console.print()
        choice = show_menu()

        if choice not in valid_choices:
            console.print("[red]Input tidak valid! Masukkan angka 0 sampai 9.[/red]")
            continue

        if choice == "1":
            show_current_room(service)

        elif choice == "2":
            show_current_room(service)
            target = Prompt.ask("Masukkan ID ruangan tujuan (misal R2)").strip().upper()
            if not target:
                console.print("[red]ID ruangan tidak boleh kosong.[/red]")
                continue
            ok, msg = service.move_player(target)
            console.print(f"[{'green' if ok else 'red'}]{msg}[/{'green' if ok else 'red'}]")
            if ok and target == service.goal_room:
                console.print(
                    Panel(
                        "[bold gold1]SELAMAT! Kamu berhasil mencapai Ruang Harta Utama (R9)![/bold gold1]",
                        border_style="gold1",
                    )
                )

        elif choice == "3":
            item = service.collect_current_item()
            if item:
                console.print(f"[bold yellow]Berhasil mengambil harta: {item}![/bold yellow]")
            else:
                console.print("[dim]Tidak ada harta di ruangan ini atau harta sudah diambil.[/dim]")

        elif choice == "4":
            ok, msg = service.backtrack()
            console.print(f"[{'yellow' if ok else 'red'}]{msg}[/{'yellow' if ok else 'red'}]")

        elif choice == "5":
            inv = service.explorer.inventory
            if not inv:
                console.print(Panel("[dim]Inventaris masih kosong (0 item).[/dim]", title="Inventaris Harta", border_style="yellow"))
            else:
                isi = "\n".join(f"• {item}" for item in inv)
                console.print(Panel(f"[yellow]{isi}[/yellow]\n\nTotal: {len(inv)} harta", title="Inventaris Harta", border_style="yellow"))

        elif choice == "6":
            history = service.history.display()
            text = " -> ".join(f"{r} ({service.rooms[r]['name']})" for r in history)
            console.print(Panel(f"[cyan]{text}[/cyan]", title="Riwayat Perjalanan Aktual (Single Linked List)", border_style="cyan"))

        elif choice == "7":
            goal = Prompt.ask("Masukkan ID ruangan tujuan BFS", default=service.goal_room).strip().upper()
            ok, result = service.find_shortest_path_bfs(goal)
            if ok:
                if len(result) == 1:
                    console.print(f"[yellow]Kamu sudah berada di lokasi tujuan ({goal}).[/yellow]")
                else:
                    path_str = " -> ".join(f"{r} ({service.rooms[r]['name']})" for r in result)
                    edges = len(result) - 1
                    console.print(
                        Panel(
                            f"[bold green]{path_str}[/bold green]\n"
                            f"Jarak: [bold]{edges}[/bold] lorong (edge)\n"
                            f"[dim]*Tidak mengubah posisi maupun Riwayat Perjalanan Aktual.[/dim]",
                            title=f"Hasil BFS ({service.explorer.current_room} -> {goal})",
                            border_style="cyan",
                        )
                    )
            else:
                console.print(f"[red]{result}[/red]")

        elif choice == "8":
            visit_order, backtrack_log = service.explore_dfs()
            order_str = " -> ".join(f"{r} ({service.rooms[r]['name']})" for r in visit_order)
            bt_str = ", ".join(backtrack_log) if backtrack_log else "Tidak ada"
            console.print(
                Panel(
                    f"[bold yellow]Urutan Kunjungan:[/bold yellow]\n{order_str}\n\n"
                    f"[bold magenta]Jejak Backtracking:[/bold magenta] {bt_str}\n"
                    f"[dim]*Tidak mengubah posisi maupun Riwayat Perjalanan Aktual.[/dim]",
                    title=f"Simulasi DFS dari {service.explorer.current_room}",
                    border_style="yellow",
                )
            )

        elif choice == "9":
            table = Table(title="Peta Adjacency List (10 Ruangan)", border_style="green")
            table.add_column("ID", style="bold cyan", justify="center")
            table.add_column("Nama Ruangan", style="white")
            table.add_column("Koneksi (Edge)", style="green")
            table.add_column("Visited", justify="center")
            for rid, info in service.rooms.items():
                conn = ", ".join(service.graph.neighbors(rid)) or "(kosong - terisolasi)"
                vis = "[green]Ya[/green]" if info["visited"] else "[dim]Belum[/dim]"
                table.add_row(rid, info["name"], conn, vis)
            console.print(table)

        elif choice == "0":
            console.print(
                Panel(
                    f"Ruangan ditemukan : [bold]{len(service.explorer.discovered_rooms)}[/bold] dari {len(service.rooms)}\n"
                    f"Total harta       : [bold yellow]{len(service.explorer.inventory)}[/bold yellow]\n"
                    f"Riwayat aktual    : [cyan]{' -> '.join(service.history.display())}[/cyan]\n\n"
                    "[bold gold1]Terima kasih telah menjelajahi Piramida Misterius![/bold gold1]",
                    title="Ringkasan Akhir Ekspedisi",
                    border_style="gold1",
                )
            )
            break


if __name__ == "__main__":
    main()
    