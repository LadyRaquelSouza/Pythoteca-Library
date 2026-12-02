#!/usr/bin/env python3
"""Compile exact Markdown Java blocks; run explicitly reviewed entry points."""
import hashlib
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs/editorial"
BLOCK = re.compile(r"^```java[^\n]*\n(.*?)^```[ \t]*$", re.M | re.S)
CLASS = re.compile(r"^public\s+(?:(?:final|abstract|strictfp)\s+)*class\s+(\w+)", re.M)
PACKAGE = re.compile(r"^package\s+([\w.]+)\s*;", re.M)
R01 = ("entrega-reproduzivel", "C", "entrega.Classificador")
MAIN = re.compile(r"\bstatic\s+void\s+main\s*\(")

# stem, unit, exact source classes, entry point, args, expected stdout or None,
# expected exception (None means exit 0). Group dependencies explicitly.
CASES = [
    ("algoritmo-execucao", "B", ["Classificacao"], "Classificacao", [], "SOMA: 13\nCLASSE: BAIXA", None),
    ("algoritmo-execucao", "D", ["Estado"], "Estado", [], "13,20,20\n20,7", None),
    ("algoritmo-execucao", "E", ["Classificacao"], "Classificacao", [], "SOMA: 20\nCLASSE: ALTA", None),
    ("algoritmo-execucao", "E", ["Divisao"], "Divisao", [], "", "java.lang.ArithmeticException: / by zero"),
    ("algoritmo-execucao", "F", ["ProjetoSoma"], "ProjetoSoma", [], "SOMA: 15\nCLASSE: ALTA", None),
    ("caractere-arquivo", "D", ["TextoUnicode"], "TextoUnicode", [], None, None),
    ("caractere-arquivo", "F", ["Intercambio"], "Intercambio", [], None, None),
    ("numeros-exatos", "B", ["EstoqueSeguro"], "EstoqueSeguro", [], None, None),
    ("numeros-exatos", "C", ["Fracoes"], "Fracoes", [], "0.30000000000000004\ntrue\nInfinity\nNaN", None),
    ("numeros-exatos", "D", ["CompraDecimal"], "CompraDecimal", [], None, None),
    ("numeros-exatos", "F", ["CompraVerificavel"], "CompraVerificavel", [], None, None),
    ("logica-circuitos", "C", ["Mascaras"], "Mascaras", [], "0\n14\n14\n10\n5", None),
    ("logica-circuitos", "F", ["UlaL01"], "UlaL01", [], None, None),
    ("decisao-evento", "C", ["ContadorEventos"], "ContadorEventos", ["--teste"], "32 verificacoes aprovadas", None),
    ("decisao-evento", "D", ["ValidacaoE01"], "ValidacaoE01", [], "38 verificacoes aprovadas", None),
    ("decisao-evento", "F", ["ModeloE01", "PainelE01", "TesteE01"], "TesteE01", [], None, None),
    ("modelo-objetos", "A", ["DemonstracaoM01"], "DemonstracaoM01", [], "Exemplo concluido", None),
    ("modelo-objetos", "B", ["IdentidadeM01"], "IdentidadeM01", [], "19 verificacoes aprovadas", None),
    ("modelo-objetos", "F", ["CadastroOficina", "TesteOficina"], "TesteOficina", [], None, None),
    ("dado-persistente", "C", ["SnapshotP01"], "SnapshotP01", [], "36 verificacoes aprovadas", None),
    ("dado-persistente", "D", ["SnapshotP01", "GravacaoP01"], "GravacaoP01", [], "Substituicao atomica observada\n9 verificacoes aprovadas", None),
    ("interfaces", "E", ["ContrasteI01"], "ContrasteI01", [], "18 verificacoes de referencia aprovadas\n256 tons de cinza verificados", None),
    ("biblioteca", "C", ["BibliotecaB01"], "BibliotecaB01", [], "51 verificacoes B01 aprovadas", None),
]
# GUI entry point is compiled as a dependency but intentionally not launched.
GUI_ONLY = {("decisao-evento", "F", "PainelE01")}


def run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, stdin=subprocess.DEVNULL,
                          capture_output=True, text=True, encoding="utf-8",
                          timeout=60, check=False)


def verify_r01(code):
    """Verify packaged source separately; keep previous case oracles unchanged."""
    with tempfile.TemporaryDirectory(prefix="pythoteca R01 ") as tmp:
        work = Path(tmp)
        source = work / "src/entrega/Classificador.java"
        source.parent.mkdir(parents=True)
        (work / "build/classes").mkdir(parents=True)
        (work / "dist").mkdir()
        data = code.encode("utf-8")
        source.write_bytes(data)
        print(f"R01 Classificador.java SHA256 {hashlib.sha256(data).hexdigest()}", flush=True)
        for command in (
            ["javac", "--release", "8", "-encoding", "UTF-8", "-d",
             "build/classes", "src/entrega/Classificador.java"],
            ["jar", "cfe", "dist/R01-1.0.0.jar", "entrega.Classificador",
             "-C", "build/classes", "."],
            ["jar", "tf", "dist/R01-1.0.0.jar"],
        ):
            result = run(command, work)
            # javac can succeed while reporting obsolete target warnings.
            # Keep diagnostics visible; runtime output oracles remain exact.
            if result.returncode or (command[0] != "javac" and result.stderr.strip()):
                raise RuntimeError(f"R01 command failed: {command}: {result.stderr}")
            print(f"R01 {command[0]} exit=0\n{result.stdout}", flush=True)
            if result.stderr:
                print(f"R01 {command[0]} diagnostics:\n{result.stderr}", flush=True)
        compiled = (work / "build/classes/entrega/Classificador.class").read_bytes()
        if compiled[:4] != bytes.fromhex("cafebabe") or int.from_bytes(compiled[6:8], "big") != 52:
            raise RuntimeError("R01 unexpected class file version")
        jar = work / "dist/R01-1.0.0.jar"
        with zipfile.ZipFile(jar) as archive:
            names = archive.namelist()
            if len(names) != len(set(names)):
                raise RuntimeError("R01 duplicate archive entries")
            if set(n for n in names if not n.endswith("/")) != {
                "META-INF/MANIFEST.MF", "entrega/Classificador.class"
            }:
                raise RuntimeError("R01 unexpected archive files")
            manifest = archive.read("META-INF/MANIFEST.MF").decode("utf-8").splitlines()
            if [line for line in manifest if line.startswith("Main-Class:")] != [
                "Main-Class: entrega.Classificador"
            ]:
                raise RuntimeError("R01 invalid main class")
            if archive.read("entrega/Classificador.class") != compiled:
                raise RuntimeError("R01 packaged class differs from compiled class")
        print(f"R01 JAR SHA256 {hashlib.sha256(jar.read_bytes()).hexdigest()}", flush=True)
        cases = [([str(n)], 0, "FAIXA: " + (
            "BASICA" if n <= 3 else "INTERMEDIARIA" if n <= 6 else "AVANCADA"
        ) + "\n", "") for n in range(1, 10)]
        cases += [(args, 2, "", "ERRO: informe um digito de 1 a 9\n") for args in (
            [], ["1", "2"], [""], ["0"], ["10"], ["03"], ["+3"], ["-3"],
            [" 3"], ["3 "], [" "], ["٣"],
        )]
        for mode, launch in (
            ("classes", ["-cp", "build/classes", "entrega.Classificador"]),
            ("jar", ["-jar", "dist/R01-1.0.0.jar"]),
        ):
            for args, status, stdout, stderr in cases:
                result = run(["java", "-Djava.awt.headless=true", "-Dfile.encoding=UTF-8",
                              *launch, *args], work)
                if (result.returncode, result.stdout, result.stderr) != (status, stdout, stderr):
                    raise RuntimeError(f"R01 {mode} {args!r}: "
                                       f"{result.returncode}, {result.stdout!r}, {result.stderr!r}")
                print(f"PASS R01 {mode} {args!r} exit={status}", flush=True)
        print(f"R01 {len(cases) * 2}/{len(cases) * 2} argument executions passed", flush=True)


def main():
    sources, mains = {}, set()
    fragments = 0
    paths = sorted(DOCS.glob("multidisciplinas-*-?.md"))
    for path in paths:
        stem, unit = path.stem.removeprefix("multidisciplinas-").rsplit("-", 1)
        for code in BLOCK.findall(path.read_text(encoding="utf-8")):
            match = CLASS.search(code)
            if not match:
                fragments += 1
                if MAIN.search(code):
                    raise RuntimeError(f"Unclassified main: {path}")
                continue
            package = PACKAGE.search(code)
            name = (package.group(1) + "." if package else "") + match.group(1)
            key = (stem, unit, name)
            if key in sources:
                raise RuntimeError(f"Duplicate class in document: {key}")
            sources[key] = code
            if MAIN.search(code):
                mains.add(key)
    registered = {(s, u, entry) for s, u, _, entry, *_ in CASES}
    registered.add(R01)
    if mains != registered | GUI_ONLY:
        raise RuntimeError(f"Entry point inventory drift: unregistered={mains-registered-GUI_ONLY}; missing={(registered|GUI_ONLY)-mains}")
    # Explicit cross-unit source dependencies; extract originals, not copies.
    dependencies = {("dado-persistente", "D", "SnapshotP01"): ("dado-persistente", "C", "SnapshotP01")}
    compiled = {dependencies.get((s, u, name), (s, u, name))
                for s, u, names, *_ in CASES for name in names}
    compiled.add(R01)
    if set(sources) != compiled:
        raise RuntimeError(f"Source inventory drift: {set(sources)^compiled}")
    print(f"Documents: {len(paths)}; complete sources: {len(sources)}; fragments excluded: {fragments}", flush=True)
    failures = []
    for stem, unit, names, entry, args, stdout, exception in CASES:
        label = f"{stem}/{unit}/{entry}"
        try:
            with tempfile.TemporaryDirectory(prefix="pythoteca-java-") as tmp:
                work = Path(tmp)
                for name in names:
                    data = sources[dependencies.get((stem, unit, name), (stem, unit, name))].encode("utf-8")
                    (work / (name + ".java")).write_bytes(data)
                    print(f"{label} {name}.java SHA256 {hashlib.sha256(data).hexdigest()}", flush=True)
                result = run(["javac", "--release", "8", "-encoding", "UTF-8",
                              *[n + ".java" for n in names]], work)
                if result.returncode:
                    raise RuntimeError("Compilation failed:\n" + result.stderr)
                for name in names:
                    data = (work / (name + ".class")).read_bytes()
                    if data[:4] != bytes.fromhex("cafebabe") or int.from_bytes(data[6:8], "big") != 52:
                        raise RuntimeError("Unexpected class file version")
                result = run(["java", "-Djava.awt.headless=true", "-Dfile.encoding=UTF-8",
                              "-cp", ".", entry, *args], work)
                print(f"{label} exit={result.returncode}\n{result.stdout}", flush=True)
                if exception:
                    if result.returncode != 1 or exception not in result.stderr:
                        raise RuntimeError("Expected exception missing: " + result.stderr)
                elif result.returncode != 0 or result.stderr.strip():
                    raise RuntimeError("Unexpected runtime error: " + result.stderr)
                if stdout is not None and result.stdout.strip() != stdout:
                    raise RuntimeError(f"Output mismatch: expected {stdout!r}")
                print(f"PASS {label} ({'output oracle' if stdout is not None else 'exit/internal checks'})", flush=True)
        except (RuntimeError, subprocess.TimeoutExpired) as exc:
            failures.append(label)
            print(f"FAIL {label}: {exc}", flush=True)
    try:
        verify_r01(sources[R01])
    except (RuntimeError, OSError, zipfile.BadZipFile, subprocess.TimeoutExpired) as exc:
        failures.append("R01")
        print(f"FAIL R01: {exc}", flush=True)
    total = len(CASES) + 1
    print(f"{total-len(failures)}/{total} entry points passed")
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
