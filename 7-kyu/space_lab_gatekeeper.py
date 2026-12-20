def get_closed_tank_ids(packets):
    result = []
    for packet in packets:
        m = packet[0] == "1"
        t = packet[1] == "1"
        e = packet[2] == "1"
        tank_id = int(packet[3:], 2)
        
        close = (not t and not e) or (not m and t) or e
        if close:
            result.append(tank_id)
            
    return result