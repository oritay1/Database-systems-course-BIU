# Helper script (NOT part of the submission).
# Reads the live bar_ai database and writes database_snapshot.md:
# an ER diagram (Mermaid), the foreign-key policies, every table's columns and rows, and the view.
# Usage:  python3 make_snapshot.py      (run after run_all.py to get the state after A8)
import datetime
from pathlib import Path

import mysql.connector

DB = "bar_ai"
OUT = Path(__file__).resolve().parent / "database_snapshot.md"

conn = mysql.connector.connect(host="localhost", user="root", password="root", port="3307", database=DB)
cur = conn.cursor()


def q(sql, params=()):
    cur.execute(sql, params)
    return cur.fetchall()


def cell(v):
    if v is None:
        return "*NULL*"
    return str(v).replace("|", "\\|")


tables = [r[0] for r in q(
    "SELECT TABLE_NAME FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s AND TABLE_TYPE='BASE TABLE' "
    "ORDER BY CREATE_TIME, TABLE_NAME", (DB,))]
views = [r[0] for r in q(
    "SELECT TABLE_NAME FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s AND TABLE_TYPE='VIEW' ORDER BY TABLE_NAME", (DB,))]

columns = {}
for t in tables:
    columns[t] = q(
        "SELECT COLUMN_NAME, COLUMN_TYPE, IS_NULLABLE, COLUMN_KEY, COLUMN_DEFAULT, EXTRA "
        "FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=%s AND TABLE_NAME=%s ORDER BY ORDINAL_POSITION", (DB, t))

fks = q(
    "SELECT k.TABLE_NAME, k.COLUMN_NAME, k.REFERENCED_TABLE_NAME, k.REFERENCED_COLUMN_NAME, r.DELETE_RULE, r.UPDATE_RULE "
    "FROM information_schema.KEY_COLUMN_USAGE k JOIN information_schema.REFERENTIAL_CONSTRAINTS r "
    "ON r.CONSTRAINT_SCHEMA=k.CONSTRAINT_SCHEMA AND r.CONSTRAINT_NAME=k.CONSTRAINT_NAME AND r.TABLE_NAME=k.TABLE_NAME "
    "WHERE k.TABLE_SCHEMA=%s AND k.REFERENCED_TABLE_NAME IS NOT NULL ORDER BY k.TABLE_NAME, k.COLUMN_NAME", (DB,))
fk_cols = {(t, c) for t, c, *_ in fks}

checks = q(
    "SELECT tc.TABLE_NAME, cc.CHECK_CLAUSE FROM information_schema.TABLE_CONSTRAINTS tc "
    "JOIN information_schema.CHECK_CONSTRAINTS cc ON cc.CONSTRAINT_SCHEMA=tc.CONSTRAINT_SCHEMA "
    "AND cc.CONSTRAINT_NAME=tc.CONSTRAINT_NAME WHERE tc.TABLE_SCHEMA=%s AND tc.CONSTRAINT_TYPE='CHECK' "
    "ORDER BY tc.TABLE_NAME", (DB,))

pk_cols = {t: [c[0] for c in columns[t] if c[3] == "PRI"] for t in tables}

md = []
md.append("# bar_ai - database snapshot\n")
md.append(f"Generated on {datetime.datetime.now():%Y-%m-%d %H:%M} from the live database "
          "(run `python3 run_all.py` first to get the state after A8).\n")
md.append("Rows per table: " + ", ".join(f"`{t}` {q(f'SELECT COUNT(*) FROM `{t}`')[0][0]}" for t in tables) + "\n")

# ---------- ER diagram ----------
md.append("## ER diagram\n")
md.append("Arrows go from the parent table (one) to the child table (many). "
          "Each line is labelled with the foreign-key column and its ON DELETE / ON UPDATE policy "
          "(NO ACTION = RESTRICT, the default).\n")
md.append("```mermaid")
md.append("erDiagram")
for t in tables:
    md.append(f"    {t} {{")
    for name, ctype, nullable, key, default, extra in columns[t]:
        base = ctype.split("(")[0]
        marks = []
        if key == "PRI":
            marks.append("PK")
        if (t, name) in fk_cols:
            marks.append("FK")
        if key == "UNI":
            marks.append("UK")
        md.append(f"        {base} {name} {','.join(marks)}".rstrip())
    md.append("    }")
for t, c, rt, rc, dr, ur in fks:
    nullable = next(col[2] for col in columns[t] if col[0] == c) == "YES"
    left = "|o" if nullable else "||"
    md.append(f'    {rt} {left}--o{{ {t} : "{c} (DEL {dr}, UPD {ur})"')
# views: a box with the view's columns, and a dashed line from every table it reads from
for v in views:
    vcols = q("SELECT COLUMN_NAME, COLUMN_TYPE FROM information_schema.COLUMNS "
              "WHERE TABLE_SCHEMA=%s AND TABLE_NAME=%s ORDER BY ORDINAL_POSITION", (DB, v))
    md.append(f"    {v} {{")
    for name, ctype in vcols:
        md.append(f"        {ctype.split('(')[0]} {name}")
    md.append("    }")
    for (src,) in q("SELECT TABLE_NAME FROM information_schema.VIEW_TABLE_USAGE "
                    "WHERE VIEW_SCHEMA=%s AND VIEW_NAME=%s ORDER BY TABLE_NAME", (DB, v)):
        md.append(f'    {src} ||..o{{ {v} : "VIEW reads from"')
md.append("```\n")
if views:
    md.append("Dashed lines = a VIEW reading from a table (not a foreign key).\n")

# ---------- foreign keys ----------
md.append("## Foreign keys and their policies\n")
md.append("| child table | column | parent table | parent column | ON DELETE | ON UPDATE |")
md.append("|---|---|---|---|---|---|")
for t, c, rt, rc, dr, ur in fks:
    md.append(f"| {t} | {c} | {rt} | {rc} | {dr} | {ur} |")
md.append("")

# ---------- CHECK constraints ----------
md.append("## CHECK constraints\n")
md.append("| table | condition |")
md.append("|---|---|")
for t, clause in checks:
    clean = clause.replace("`", "").replace("_utf8mb4", "").replace("\\'", "'")
    md.append(f"| {t} | `{cell(clean)}` |")
md.append("")

# ---------- tables ----------
md.append("## Tables\n")
for t in tables:
    rows = q(f"SELECT * FROM `{t}`" + (f" ORDER BY {', '.join(pk_cols[t])}" if pk_cols[t] else ""))
    md.append(f"### {t} ({len(rows)} rows)\n")
    md.append("| column | type | NULL allowed | key | default | extra |")
    md.append("|---|---|---|---|---|---|")
    for name, ctype, nullable, key, default, extra in columns[t]:
        k = "PK" if key == "PRI" else ("UNIQUE" if key == "UNI" else "")
        if (t, name) in fk_cols:
            k = (k + " FK").strip()
        md.append(f"| {name} | {ctype} | {nullable} | {k} | {cell(default) if default is not None else ''} | {extra} |")
    md.append("")
    names = [c[0] for c in columns[t]]
    md.append("| " + " | ".join(names) + " |")
    md.append("|" + "---|" * len(names))
    for r in rows:
        md.append("| " + " | ".join(cell(v) for v in r) + " |")
    md.append("")

# ---------- views ----------
for v in views:
    cur.execute(f"SELECT * FROM `{v}`")
    rows = cur.fetchall()
    names = [d[0] for d in cur.description]
    md.append(f"## View: {v} ({len(rows)} rows)\n")
    md.append("| " + " | ".join(names) + " |")
    md.append("|" + "---|" * len(names))
    for r in rows:
        md.append("| " + " | ".join(cell(x) for x in r) + " |")
    md.append("")

OUT.write_text("\n".join(md), encoding="utf-8")
conn.close()
print(f"Wrote {OUT}")
