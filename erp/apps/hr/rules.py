"""Langage des Réglementations : un sous-ensemble sûr de JavaScript, interprété
(jamais `eval`/`exec`).

    // commentaire
    const net = SALIMP * 12 * (1 - p.abattement) - CNPS_SAL * 12 - p.forfait;
    if (SALBRUT < p.seuil) return 0;
    return bareme('IRPP', Math.max(0, net)) / 12;

Instructions : `const|let|var x = expr;`, `x = expr;`, `if (expr) instr [else instr]`,
blocs `{ … }`, `return expr;`. Expressions : nombres, chaînes, variables, `p.<param>`,
+ - * / %, comparaisons, && || !, ternaire `a ? b : c`, appels de fonctions de la
liste blanche (Math.min/max/floor/ceil/round/abs, bareme, min, max, round, floor, ceil).
Garde-fous : 5 000 étapes au plus, résultat numérique ≥ 0."""
import math
import re
from decimal import Decimal

from apps.core.errors import BusinessError

TOKEN = re.compile(r"""\s*(?:
    (?P<num>\d+(?:\.\d+)?)|
    (?P<str>'[^']*'|"[^"]*")|
    (?P<name>[A-Za-z_][A-Za-z0-9_]*)|
    (?P<op>===|!==|==|!=|<=|>=|&&|\|\||[-+*/%<>!=(){};,.?:])
)""", re.X)
MAX_STEPS = 5000


class RuleError(Exception):
    def __init__(self, msg, line=None):
        super().__init__(f"{msg}" + (f" (ligne {line})" if line else ""))
        self.line = line


def tokenize(src):
    src = re.sub(r"//[^\n]*", "", src or "")
    out, pos, line = [], 0, 1
    while pos < len(src):
        m = TOKEN.match(src, pos)
        if not m or m.end() == pos:
            if src[pos:].strip() == "":
                break
            raise RuleError(f"Caractère inattendu « {src[pos:].strip()[:1]} »", line + src[:pos].count("\n"))
        kind = m.lastgroup
        line_no = 1 + src[:m.start(kind)].count("\n")
        out.append((kind, m.group(kind), line_no))
        pos = m.end()
    out.append(("end", None, line_no if out else 1))
    return out


class Parser:
    """Analyse descendante → arbre de tuples."""

    def __init__(self, src):
        self.t, self.i = tokenize(src), 0

    def peek(self, v=None):
        k, val, _l = self.t[self.i]
        return val == v if v is not None else (k, val)

    def take(self, v=None):
        k, val, line = self.t[self.i]
        if v is not None and val != v:
            raise RuleError(f"« {v} » attendu, « {val or 'fin'} » trouvé", line)
        self.i += 1
        return k, val, line

    def program(self):
        body = []
        while self.t[self.i][0] != "end":
            body.append(self.stmt())
        return ("block", body)

    def stmt(self):
        k, v = self.peek()
        if v == "{":
            self.take("{")
            body = []
            while not self.peek("}"):
                if self.t[self.i][0] == "end":
                    raise RuleError("« } » manquant", self.t[self.i][2])
                body.append(self.stmt())
            self.take("}")
            return ("block", body)
        if v in ("const", "let", "var"):
            self.take()
            _k, name, line = self.take()
            if _k != "name":
                raise RuleError("Nom de variable attendu", line)
            self.take("=")
            e = self.expr()
            self.semi()
            return ("set", name, e)
        if v == "if":
            self.take()
            self.take("(")
            c = self.expr()
            self.take(")")
            a = self.stmt()
            b = None
            if self.peek("else"):
                self.take()
                b = self.stmt()
            return ("if", c, a, b)
        if v == "return":
            self.take()
            e = self.expr()
            self.semi()
            return ("return", e)
        if k == "name" and self.t[self.i + 1][1] == "=":
            _k, name, _l = self.take()
            self.take("=")
            e = self.expr()
            self.semi()
            return ("set", name, e)
        e = self.expr()
        self.semi()
        return ("expr", e)

    def semi(self):
        if self.peek(";"):
            self.take()

    def expr(self):
        c = self.or_()
        if self.peek("?"):
            self.take()
            a = self.expr()
            self.take(":")
            b = self.expr()
            return ("tern", c, a, b)
        return c

    def _bin(self, nxt, ops):
        left = nxt()
        while self.peek()[1] in ops and self.peek()[0] == "op":
            _k, op, _l = self.take()
            left = ("bin", op, left, nxt())
        return left

    def or_(self):
        return self._bin(self.and_, ("||",))

    def and_(self):
        return self._bin(self.cmp, ("&&",))

    def cmp(self):
        return self._bin(self.add, ("<", ">", "<=", ">=", "==", "!=", "===", "!=="))

    def add(self):
        return self._bin(self.mul, ("+", "-"))

    def mul(self):
        return self._bin(self.unary, ("*", "/", "%"))

    def unary(self):
        if self.peek("-") or self.peek("!") or self.peek("+"):
            _k, op, _l = self.take()
            return ("un", op, self.unary())
        return self.postfix()

    def postfix(self):
        k, v, line = self.take()
        if k == "num":
            node = ("num", Decimal(v))
        elif k == "str":
            node = ("str", v[1:-1])
        elif k == "name":
            if v in ("true", "false"):
                node = ("num", Decimal(1 if v == "true" else 0))
            else:
                node = ("var", v)
        elif v == "(":
            node = self.expr()
            self.take(")")
        else:
            raise RuleError(f"Expression attendue, « {v or 'fin'} » trouvé", line)
        while True:
            if self.peek("."):
                self.take()
                _k, attr, line = self.take()
                if node[0] != "var":
                    raise RuleError("Accès de membre non autorisé", line)
                node = ("var", f"{node[1]}.{attr}")
            elif self.peek("("):
                self.take()
                args = []
                while not self.peek(")"):
                    args.append(self.expr())
                    if self.peek(","):
                        self.take()
                self.take(")")
                if node[0] != "var":
                    raise RuleError("Appel non autorisé", line)
                node = ("call", node[1], args)
            else:
                return node


class _Return(Exception):
    def __init__(self, v):
        self.v = v


def _d(x):
    return x if isinstance(x, Decimal) else Decimal(str(x))


FUNCS = {
    "min": lambda *a: min(_d(x) for x in a), "max": lambda *a: max(_d(x) for x in a),
    "floor": lambda x: Decimal(math.floor(_d(x))), "ceil": lambda x: Decimal(math.ceil(_d(x))),
    "round": lambda x: _d(x).quantize(Decimal(1), "ROUND_HALF_UP"), "abs": lambda x: abs(_d(x)),
}
FUNCS.update({f"Math.{k}": v for k, v in FUNCS.items()})


def parse_params(text):
    out = {}
    for part in (text or "").split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            try:
                out[k.strip()] = Decimal(v.strip())
            except Exception:
                out[k.strip()] = v.strip()
    return out


def compile_rule(source):
    """Analyse (erreur de syntaxe → BusinessError avec la ligne)."""
    try:
        return Parser(source).program()
    except RuleError as e:
        raise BusinessError("RULE_SYNTAX", field="source", detail=str(e))


def run(tree, variables, params=None, scale_fn=None):
    env = dict(variables)
    for k, v in (params or {}).items():
        env[f"p.{k}"] = v
    steps = [0]

    def ev(n):
        steps[0] += 1
        if steps[0] > MAX_STEPS:
            raise RuleError("Formule trop longue (limite d'exécution atteinte)")
        t = n[0]
        if t == "num" or t == "str":
            return n[1]
        if t == "var":
            if n[1] not in env:
                raise RuleError(f"Variable inconnue : {n[1]}")
            return env[n[1]]
        if t == "un":
            v = ev(n[2])
            return -_d(v) if n[1] == "-" else (_d(v) if n[1] == "+" else Decimal(0 if truthy(v) else 1))
        if t == "bin":
            op = n[1]
            if op == "&&":
                a = ev(n[2])
                return ev(n[3]) if truthy(a) else a
            if op == "||":
                a = ev(n[2])
                return a if truthy(a) else ev(n[3])
            a, b = _d(ev(n[2])), _d(ev(n[3]))
            if op == "+": return a + b
            if op == "-": return a - b
            if op == "*": return a * b
            if op == "/":
                if b == 0:
                    raise RuleError("Division par zéro")
                return a / b
            if op == "%": return a % b if b else Decimal(0)
            return Decimal(1 if {"<": a < b, ">": a > b, "<=": a <= b, ">=": a >= b, "==": a == b, "===": a == b,
                                  "!=": a != b, "!==": a != b}[op] else 0)
        if t == "tern":
            return ev(n[2]) if truthy(ev(n[1])) else ev(n[3])
        if t == "call":
            name, args = n[1], [ev(a) for a in n[2]]
            if name == "bareme":
                if scale_fn is None:
                    raise RuleError("bareme() indisponible ici")
                return _d(scale_fn(str(args[0]), _d(args[1])))
            fn = FUNCS.get(name)
            if fn is None:
                raise RuleError(f"Fonction non autorisée : {name}")
            return fn(*args)
        raise RuleError("Instruction inattendue")

    def ex(n):
        t = n[0]
        if t == "block":
            for s in n[1]:
                ex(s)
        elif t == "set":
            env[n[1]] = ev(n[2])
        elif t == "if":
            if truthy(ev(n[1])):
                ex(n[2])
            elif n[3] is not None:
                ex(n[3])
        elif t == "return":
            raise _Return(ev(n[1]))
        else:
            ev(n[1])

    try:
        ex(tree)
    except _Return as r:
        return max(Decimal(0), _d(r.v))
    return Decimal(0)


def truthy(v):
    return bool(v) if not isinstance(v, Decimal) else v != 0


def evaluate(source, variables, params_text="", scale_fn=None):
    tree = compile_rule(source)
    try:
        return run(tree, variables, parse_params(params_text), scale_fn)
    except RuleError as e:
        raise BusinessError("RULE_RUNTIME", detail=str(e))
