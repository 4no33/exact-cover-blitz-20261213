import os
import sys

TOK = {str(i).encode(): 1 << i for i in range(64)}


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
    for i, m in enumerate(masks):
        bit = 1 << i
        while m:
            lsb = m & -m
            col_rows[lsb.bit_length() - 1] |= bit
            m ^= lsb
    conflict = [0] * R
    for i, m in enumerate(masks):
        cm = 0
        while m:
            lsb = m & -m
            cm |= col_rows[lsb.bit_length() - 1]
            m ^= lsb
        conflict[i] = cm
    cr = col_rows
    cf = conflict
    mk = masks

    def oracle(covered, allowed):
        if covered == full:
            return []
        best_cands = 0
        best_n = 100
        mm = full ^ covered
        while mm:
            lsb = mm & -mm
            cands = cr[lsb.bit_length() - 1] & allowed
            n = cands.bit_count()
            if n == 0:
                return None
            if n < best_n:
                best_n = n
                best_cands = cands
                if n == 1:
                    break
            mm ^= lsb
        cands = best_cands
        while cands:
            lsb = cands & -cands
            r = lsb.bit_length() - 1
            res = oracle(covered | mk[r], allowed & ~cf[r])
            if res is not None:
                res.append(r)
                return res
            cands ^= lsb
        return None

    seen = set()
    allowed = 0
    for i, m in enumerate(masks):
        if m not in seen:
            seen.add(m)
            allowed |= 1 << i
    witness = oracle(0, allowed)
    if witness is None:
        return None
    in_wit = [False] * R
    for r in witness:
        in_wit[r] = True
    covered = 0
    chosen = []
    for i in range(R):
        if covered == full:
            break
        m = masks[i]
        if m & covered or not (allowed >> i) & 1:
            continue
        if in_wit[i]:
            chosen.append(i)
            covered |= m
            allowed &= ~conflict[i]
        else:
            res = oracle(covered | m, allowed & ~conflict[i])
            if res is not None:
                chosen.append(i)
                covered |= m
                allowed &= ~conflict[i]
                in_wit = [False] * R
                for r in res:
                    in_wit[r] = True
            else:
                allowed &= ~(1 << i)
    return chosen


def solve(data):
    lines = data.split(b"\n")
    if lines and lines[0].startswith(b"\xef\xbb\xbf"):
        lines[0] = lines[0][3:]
    pos = 0
    while pos < len(lines) and not lines[pos].strip():
        pos += 1
    T = int(lines[pos])
    pos += 1
    out = []
    tg = TOK.__getitem__
    for _ in range(T):
        while pos < len(lines) and not lines[pos].strip():
            pos += 1
        head = lines[pos].split()
        pos += 1
        R = int(head[0])
        C = int(head[1])
        masks = [sum(map(tg, lines[pos + j].split())) for j in range(R)]
        pos += R
        ans = solve_instance(masks, R, C)
        out.append("-1" if ans is None else " ".join(map(str, ans)))
    return "\n".join(out) + "\n"


def main():
    inp = "/input"
    if os.path.isdir(inp):
        names = [n for n in os.listdir(inp) if n.endswith(".in")]
        if names:
            name = names[0]
            with open(os.path.join(inp, name), "rb") as f:
                data = f.read()
            result = solve(data)
            os.makedirs("/output", exist_ok=True)
            out_path = os.path.join("/output", name[:-3] + ".out")
            with open(out_path, "w") as f:
                f.write(result)
            os.chmod(out_path, 0o644)
            return
    data = sys.stdin.buffer.read()
    if data.strip():
        sys.stdout.write(solve(data))


if __name__ == "__main__":
    main()
