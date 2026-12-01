# CME FedWatch block (next FOMC meeting, Dec. 9, 2026). Every figure has its source and date; nothing is invented.
#  NOW  - NBD (Every Economic Daily), 2026-12-01 06:14 Beijing time (= Nov 30, 23:14 Spain), quoting "CME FedWatch":
#         no change 0%, hike 25 bp 94.1%, hike 50 bp 5.9%. Cumulative to the Jan. 27 meeting: +25 bp 31.4%, +50 bp 64.6%, +75 bp 3.9% (no change 0.0%).
#         Incrypted, Dec. 1 (13:35 UTC), quoting CME FedWatch: 25 bp about 95%, 50 bp about 5%, hold close to zero (agrees).
#  PREV - Investing.com (S. Tecson), published 11/27/2026 4:32 PM ET, quoting CME FedWatch "as of early Friday, Nov. 27":
#         hike 25 bp 99.2%; the 50 bp hike "is zero". The no-change figure of that day was not printed, so it is left empty.
#  Discarded on purpose: a tracker that listed 30% hold and 99.7% hike (does not add up) and a Dec. 1 tool page showing 98.5% (conflicts with CME's own figures reported above).
# Applied only when the site has no fedWatch yet, so what the owner edits in the editor is never overwritten.
FW = {
 "meeting": "2026-12-09",
 "target": "3.75–4.00",
 "asof": "Nov 30, 2026, 23:14 (Spain time)",
 "asof_es": "30 nov 2026, 23:14 (hora de España)",
 "asof_fr": "30 nov. 2026, 23 h 14 (heure d’Espagne)",
 "asof_it": "30 nov 2026, 23:14 (ora spagnola)",
 "asof_pt": "30 nov 2026, 23:14 (hora de Espanha)",
 "asof_zh": "2026年11月30日 23:14（西班牙时间）",
 "asof_ko": "2026년 11월 30일 23:14(스페인 시간)",
 "prevLabel": "Nov 27",
 "prevLabel_es": "27 nov",
 "prevLabel_fr": "27 nov.",
 "prevLabel_it": "27 nov",
 "prevLabel_pt": "27 nov",
 "prevLabel_zh": "11月27日",
 "prevLabel_ko": "11월 27일",
 "src": "CME FedWatch · NBD (Dec 1) · Incrypted (Dec 1) · Investing.com (Nov 27)",
 "p": {
  "hold": {"r": "3.75–4.00", "now": 0.0},
  "up25": {"r": "4.00–4.25", "now": 94.1, "prev": 99.2},
  "up50": {"r": "4.25–4.50", "now": 5.9, "prev": 0.0},
 },
 "note": "Cumulative odds by the Jan. 27 meeting: +25 bp 31.4%, +50 bp 64.6%, +75 bp 3.9%.",
 "note_es": "Probabilidad acumulada hasta la reunión del 27 de enero: +25 pb 31,4 %, +50 pb 64,6 %, +75 pb 3,9 %.",
 "note_fr": "Probabilités cumulées d’ici la réunion du 27 janvier : +25 pb 31,4 %, +50 pb 64,6 %, +75 pb 3,9 %.",
 "note_it": "Probabilità cumulate fino alla riunione del 27 gennaio: +25 pb 31,4%, +50 pb 64,6%, +75 pb 3,9%.",
 "note_pt": "Probabilidades acumuladas até à reunião de 27 de janeiro: +25 pb 31,4%, +50 pb 64,6%, +75 pb 3,9%.",
 "note_zh": "截至 1 月 27 日会议的累计概率：累计加息 25 个基点 31.4%，50 个基点 64.6%，75 个基点 3.9%。",
 "note_ko": "1월 27일 회의까지의 누적 확률: 25bp 인상 31.4%, 50bp 인상 64.6%, 75bp 인상 3.9%.",
}

def apply_fedwatch(base):
    import copy
    if base.get('fedWatch'):
        return 'kept (already in the site)'
    base['fedWatch'] = copy.deepcopy(FW)
    return 'added'
