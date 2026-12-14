import json, io

p = 'data.json'
d = json.load(open(p, encoding='utf-8'))

MAIN = 'https://www.threads.com/@kkulpicklog/post/Dg6txfxn-pP'
REPLY = 'https://www.threads.com/@kkulpicklog/post/Dg6t2d2H-or'

# 1) contents: append threads-41 (replace if already present)
d['contents'] = [c for c in d['contents'] if c.get('id') != 'threads-41']
d['contents'].append({
    "id": "threads-41",
    "platform": "스레드",
    "platform_key": "threads",
    "kind": ("스레드 · 본문 1/1 게시 + 2/2 대댓글에 제휴링크·대가성 문구(쿠팡 상품 카드 자동 첨부) · "
             f"대댓글 URL {REPLY} · 본문 416자(500자 한도, 736자 원고에서 압축) · 8,400원(정가 18,000원 53% 할인) · "
             "첫 구매 웰컴백 쿠폰 1,000원 → 7,400원 · 로켓배송 무료배송 · 12/15(화) 도착 · "
             "오전 threads.com 스플래시 장애로 미발행 → 12-14 14:35 재시도로 게시"),
    "title": "스레드 ㊶ 냉장고 계란, 이제 안 깨져요 | 자동 오픈 계란 보관함 3단 30구 8,400원",
    "url": MAIN,
})

# 2) KPIs
for k in d['kpis']:
    if k['id'] == 'contents':
        k['value'] = '143'
        k['sub'] = ("블로그 17 · 스레드 37 · 숏폼 89 (17·18탄 블로그 미발행 · "
                    "41탄은 12-14 오전 유튜브·틱톡 발행, 스레드는 threads.com 장애로 미발행이었다가 14:35 재시도로 게시 완료 · "
                    "35·39탄은 운영자 직접 제작 10초 영상 그대로 · 32탄은 도착일 12/23 변경으로 건너뜀)")

# 3) content mix
for m in d['content_mix']:
    if m['label'] == '스레드':
        m['value'] = 37

# 4) platform status — threads
for s in d['platform_status']:
    if s['name'] == '스레드':
        s['state'] = '가동 중'
        s['state_key'] = 'active'
        s['detail'] = ("12-14 14:35 재시도 성공 — 41탄 본문 Dg6txfxn-pP 게시 + 대댓글 Dg6t2d2H-or"
                       "(제휴링크·대가성 문구·쿠팡 상품 카드) 정상 노출, 답글 1. "
                       "오전 09~10시에는 threads.com이 스플래시 화면에서 마운트되지 않아 게시 불가였고(새 세션 포함), "
                       "14:3x 접속에서는 홈이 정상 로드돼 바로 게시됨. 피드에는 '문제가 발생했습니다' 오류가 뜨지만 게시·답글에는 영향 없음. "
                       "프로필·인사이트 화면은 이번에도 빈 화면으로 렌더되지 않아 팔로워 수는 미확인(이전 값 추정 안 함).")

# 5) checklist — new entry on top
d['checklist'] = [c for c in d['checklist'] if c.get('id') != 'pub-41']
d['checklist'].insert(0, {
    "id": "pub-41",
    "task": "41탄 자동 오픈 계란 보관함 3채널 발행 — 완료(12-14 09:43~10:05 유튜브·틱톡 / 14:35 스레드)",
    "detail": ("유튜브 EXmmDtoMhQk(공개·아동용 아님·0:34) · 틱톡 7718958081064865030('모두'로 재설정, 댓글 1) · "
               "스레드 Dg6txfxn-pP + 대댓글 Dg6t2d2H-or. 발행 전 09:44 쿠팡 실화면에서 8,400원(정가 18,000원 53%)·쿠폰가 7,400원·"
               "상품평 11,589개·로켓배송·12/15(화) 도착 확인(원고와 일치해 문구 수정 없음). "
               "스레드는 오전 threads.com이 스플래시에서 마운트되지 않아 실패했고, 오후 14:35 재시도에서 홈·작성창이 정상 로드돼 "
               "411자 압축본 본문과 제휴링크·대가성 문구 대댓글을 게시."),
    "urgent": False,
    "done": True,
})

# 6) meta
d['meta']['updated_at'] = '2026-12-14'
d['meta']['updated_label'] = '2026년 12월 14일 14:40 기준'
d['meta']['note'] = d['meta']['note'].replace(
    "스레드는 threads.com 웹 앱이 스플래시 화면에서 마운트되지 않아(새 세션 재시도 포함) 게시 실패, 원고만 준비됨.",
    "스레드는 오전 threads.com 웹 앱이 스플래시 화면에서 마운트되지 않아(새 세션 재시도 포함) 게시 실패였다가, "
    "14:35 재시도에서 홈이 정상 로드돼 본문 Dg6txfxn-pP + 제휴링크·대가성 문구 대댓글 Dg6t2d2H-or 게시 완료 — 41탄 3채널 모두 발행."
)

with io.open(p, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write('\n')

from collections import Counter
print(Counter(c['platform_key'] for c in d['contents']))
print(len(d['contents']))
