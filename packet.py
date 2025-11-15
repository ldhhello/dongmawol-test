from io import BytesIO
import struct

def to_packet(method: int, data: list[bytes]):
    stream = BytesIO()

    size = 12
    for b in data:
        size += 4 + len(b)
    
    stream.write(struct.pack('>III', size, method, len(data)))
    for b in data:
        stream.write(struct.pack('>I', len(b)))
        stream.write(b)

    return stream.getvalue()