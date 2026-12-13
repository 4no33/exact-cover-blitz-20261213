import os
import sys

TOK = {str(i).encode(): 1 << i for i in range(30)}
NUM = {str(i).encode(): i for i in range(65)}
NUMB = [str(i).encode() for i in range(64)]


def solve_instance(masks, R, C):
    """Lexicographically smallest exact cover (sorted row list), or None.

    Greedy row inclusion in index order: row i belongs to the lex-min cover
    iff some exact cover extends the chosen prefix with i (the cover that
    contains the smallest index of the symmetric difference is lex-smaller).
    Feasibility is decided by an MRV bitmask exact-cover search; a witness
    solution is kept so rows already in it need no new search.
    """
    full = (1 << C) - 1
    col_rows = [0] * C
    bit = 1
    for m in masks:
        mm = m
        while mm:
            lsb = mm & -mm
            col_rows[lsb.bit_length() - 1] |= bit
            mm ^= lsb
        bit <<= 1
    for cr_ in col_rows:
        if not cr_:
            return None
    conflict = [None] * R
    cr, cf, mk = col_rows, conflict, masks
    bc = int.bit_count

    def oracle(covered, allowed, cr=cr, cf=cf, mk=mk, full=full, bc=bc):
        chosen = []
        while True:
            if covered == full:
                return chosen
            best_cands = 0
            best_n = 100
            mm = full ^ covered
            while mm:
                c = mm.bit_length() - 1
                mm ^= 1 << c
                cands = cr[c] & allowed
                n = bc(cands)
                if n == 0:
                    best_n = 0
                    break
                if n < best_n:
                    best_n = n
                    best_cands = cands
                    if n == 1:
                        break
            if best_n == 0:
                return None
            if best_n == 1:
                r = best_cands.bit_length() - 1
                chosen.append(r)
                covered |= mk[r]
                c = cf[r]
                if c is None:
                    c = 0
                    _m = mk[r]
                    while _m:
                        _lsb = _m & -_m
                        c |= cr[_lsb.bit_length() - 1]
                        _m ^= _lsb
                    cf[r] = c
                allowed &= ~c
                continue
            cands = best_cands
            while cands:
                lsb = cands & -cands
                r = lsb.bit_length() - 1
                c = cf[r]
                if c is None:
                    c = 0
                    _m = mk[r]
                    while _m:
                        _lsb = _m & -_m
                        c |= cr[_lsb.bit_length() - 1]
                        _m ^= _lsb
                    cf[r] = c
                res = oracle(covered | mk[r], allowed & ~c)
                if res is not None:
                    chosen.append(r)
                    chosen += res
                    return chosen
                cands ^= lsb
            return None

    seen = set()
    allowed = 0
    bit = 1
    for m in masks:
        if m not in seen:
            seen.add(m)
            allowed |= bit
        bit <<= 1
    def fill(i):
        c = 0
        m = masks[i]
        while m:
            lsb = m & -m
            c |= col_rows[lsb.bit_length() - 1]
            m ^= lsb
        conflict[i] = c
        return c

    witness = oracle(0, allowed)
    if witness is None:
        return None
    wit = 0
    for r in witness:
        wit |= 1 << r
    covered = 0
    chosen = []
    bit = 1
    for i in range(R):
        if covered == full:
            break
        m = masks[i]
        if not (m & covered) and (allowed & bit):
            if wit & bit:
                chosen.append(i)
                covered |= m
                allowed &= ~(conflict[i] if conflict[i] is not None else fill(i))
            else:
                res = oracle(covered | m, allowed & ~(conflict[i] if conflict[i] is not None else fill(i)))
                if res is not None:
                    chosen.append(i)
                    covered |= m
                    allowed &= ~(conflict[i] if conflict[i] is not None else fill(i))
                    wit = 0
                    for r in res:
                        wit |= 1 << r
                else:
                    allowed &= ~bit
        bit <<= 1
    return chosen


def solve(data):
    if data[:3] == b"\xef\xbb\xbf":
        data = data[3:]
    lines = data.split(b"\n")
    pos = 0
    while not lines[pos]:
        pos += 1
    T = int(lines[pos])
    pos += 1
    out = []
    tg = TOK.__getitem__
    ng = NUM.__getitem__
    for _ in range(T):
        while not lines[pos]:
            pos += 1
        head = lines[pos].split()
        pos += 1
        R = ng(head[0])
        C = ng(head[1])
        masks = [sum(map(tg, lines[pos + j].split())) for j in range(R)]
        pos += R
        ans = solve_instance(masks, R, C)
        out.append(b"-1" if ans is None
                   else b" ".join([NUMB[i] for i in ans]))
    return b"\n".join(out) + b"\n"


def run_file(inp, outp):
    fd = os.open(inp, os.O_RDONLY)
    chunks = []
    while True:
        b = os.read(fd, 1048576)
        if not b:
            break
        chunks.append(b)
    os.close(fd)
    result = solve(b"".join(chunks))
    try:
        ofd = os.open(outp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    except OSError:
        os.makedirs(os.path.dirname(outp), exist_ok=True)
        ofd = os.open(outp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    os.write(ofd, result)
    os.fchmod(ofd, 0o644)
    os.close(ofd)


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    for n in names:
        if n.endswith(".in"):
            run_file("/input/" + n, "/output/" + n[:-3] + ".out")
            os._exit(0)
    inp = os.environ.get("MAKEFUN_INPUT_DIR")
    outp = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if inp and outp:
        for n in os.listdir(inp):
            if n.endswith(".in"):
                run_file(os.path.join(inp, n),
                         os.path.join(outp, n[:-3] + ".out"))
                os._exit(0)
    data = sys.stdin.buffer.read()
    if data.strip():
        sys.stdout.buffer.write(solve(data))


if __name__ == "__main__":
    main()
