"""Check that pikepdf was built with its Rust JBIG2 decoder, and that it works.

Without Rust, upstream's build can leave the decoder out and still succeed.
"""

import struct

from pikepdf.jbig2 import BuiltinJBIG2Decoder, get_decoder

decoder = get_decoder()
assert isinstance(decoder, BuiltinJBIG2Decoder), decoder

# A JBIG2 page information segment (type 48): a blank 8x3 page without regions
page_info = struct.pack(">IIIIBH", 8, 3, 0, 0, 0, 0)
page = struct.pack(">IBBBI", 0, 48, 0, 1, len(page_info)) + page_info
assert decoder.decode_jbig2(page, b"") == b"\xff" * 3
