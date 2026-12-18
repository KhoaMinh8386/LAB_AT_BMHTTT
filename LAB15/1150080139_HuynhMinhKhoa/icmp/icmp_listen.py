from pathlib import Path
from scapy.all import ICMP, IP, conf, sniff, wrpcap

OUTPUT = Path(__file__).resolve().with_name("icmp_original.pcap")

def find_loopback():
    for card in conf.ifaces.values():
        if "npf_loopback" in card.network_name.lower():
            return card
        if card.name == "lo":
            return card
    raise SystemExit("Khong thay Loopback. Kiem tra Npcap.")

def show_packet(packet):
    if IP in packet and ICMP in packet:
        ip, icmp = packet[IP], packet[ICMP]
        print(f"{ip.src} -> {ip.dst} | Type={icmp.type} Code={icmp.code} ID={icmp.id} Seq={icmp.seq}")

if __name__ == "__main__":
    OUTPUT.unlink(missing_ok=True)
    iface = find_loopback()
    print("Dang nghe tren card:", iface.name)
    packets = sniff(iface=iface, filter="icmp and host 127.0.0.1",
                    prn=show_packet, timeout=30, count=6,
                    started_callback=lambda: print("Waiting fpr local ping (30 seconds)...", flush=True))
    requests = [p for p in packets if IP in p and ICMP in p and p[ICMP].type == 8]
    if requests:
        wrpcap(str(OUTPUT), [requests[0][IP]])
        print("Saved:", OUTPUT.name)
    else:
        print("No echo request captured.")
