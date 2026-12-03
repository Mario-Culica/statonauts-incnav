"""Data Use rules (v2): detect statistical statements about forcibly displaced and stateless persons in policy
documents, and whether they name the source of the figure.

v1 counted any sentence with an FDP term and any number, and treated any mention of "IGI" as a source.
Second coding of 50 sentences showed v1 was wrong: the 14 "attributed" sentences all matched
"Responsabil: MAI prin IGI" (an action-plan field) and only 4 of 50 sentences were statistical statements.
v2 below is validated on the same 50 coded sentences (see analysis/statistica/H6_esantion_dubla_codare.csv).
3 Dec 2026: a hand check of all 24 statements found "Conform EUROSTAT, ..." (AMIF Programme) missed; the last SOURCE
alternative ("conform/potrivit" + a named producer) was added. The 50-sentence sample gives the same result.
"""
import re

FDP = re.compile(r"azil|refugia|protec[țţ]ie (temporar|interna)|apatrid|ucrain", re.I)
# a quantity next to a population / caseload noun (not a year, article or section number)
QTY = re.compile(r"(?<![\d/.])(\d{1,3}(?:[.,]\d{3})+|\d+(?:,\d+)?\s*%|\d{1,6})(?![\d/])\s*(?:de\s+)?"
                 r"(cereri|solicitan|persoane|stră?ini|străini|cetățeni|cetăţeni|beneficiari|refugia|cazuri|măsuri|permise|decizii|minori|apatrizi|%)", re.I)
SCAFFOLD = re.compile(r"Termen:|Responsabil:|Surse de finan|Indicator de monitorizare|Obiectiv (general|specific)|\bOS \d|\.{5,}|\bimage\b|"
                      r"Regulament|Directiv|Legea|\bLege\b|\bHG\b|\bOUG\b|\bnr\.\s*\d|\b\d+/\d{4}\b", re.I)
SOURCE = re.compile(r"\b(conform (datelor|statisticilor|informa[țţ]iilor|raport)|potrivit|sursa|surse(le)? de date|date(le)? (furnizate|publicate|statistice|raportate)|statisticil?e)\b.{0,80}"
                    r"(IGI|Inspectoratul|INS\b|Institutul Na[țţ]ional de Statistic|Eurostat|UNHCR|EUAA|OIM|IOM|ANOFM|Ministerul)|"
                    r"\b(IGI|INS|Eurostat|UNHCR|EUAA)\b.{0,30}\b(a|au)\s+(înregistrat|raportat|publicat|emis)|"
                    r"la nivelul (structurilor .{0,40})?IGI au fost (înregistrate|emise|soluționate)|"
                    r"\b(conform|potrivit)\s+(EUROSTAT|INS|IGI|UNHCR|EUAA|OIM|IOM|ANOFM)\b", re.I)


def split_sentences(text):
    return re.split(r"(?<=[.;])\s+", " ".join(text.split()))


def is_stat(s):
    return bool(FDP.search(s) and QTY.search(s) and not SCAFFOLD.search(s))


def is_attributed(s):
    return bool(SOURCE.search(s))
