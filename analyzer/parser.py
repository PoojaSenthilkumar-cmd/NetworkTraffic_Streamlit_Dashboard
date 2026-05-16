from scapy.all import PcapReader # rdcap (slower alternative)
import pandas as pd
# import pyshark (slower alternative)
from scapy.layers.inet import IP, TCP, UDP

def load_pcap(file_path):
    # packets = rdcap(file_path)
    packet_data = []
    with PcapReader(file_path) as packets:
        for pkt in packets:
            try:
                if IP in pkt:
                    protocol = "OTHER"
                    src_port = None
                    dst_port = None
                    tcp_flags = None
                    seq_num = None
                    ack_num = None

                    #TCP
                    if TCP in pkt:
                        protocol = "TCP"
                        src_port = pkt[TCP].sport
                        dst_port = pkt[TCP].dport
                        tcp_flags = pkt[TCP].flags
                        seq_num = pkt[TCP].seq
                        ack_num = pkt[TCP].ack
                    #UDP
                    elif UDP in pkt:
                        protocol = "UDP"
                        src_port = pkt[UDP].sport
                        dst_port = pkt[UDP].dport
                    
                    packet_data.append({
                        "time": float(pkt.time),
                        "src_ip": pkt[IP].src,
                        "dst_ip": pkt[IP].dst,
                        "protocol": protocol,
                        "sr_port": src_port,
                        "dst_port": dst_port,
                        "packet_length": len(pkt),
                        # "tcp_flags_raw": tcp_flags, # raw object/int for logic
                        "tcp_flags": str(tcp_flags), # converted into in string readable display
                        "seq_num": seq_num,
                        "ack_num": ack_num
                    })

            except Exception:
                continue

    return pd.DataFrame(packet_data)