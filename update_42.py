#!/usr/bin/env python3
"""42탄 크리스마스 로얄 파티커튼세트 3채널 발행 반영 (2026-12-14)."""
import json

P = 'data.json'
d = json.load(open(P, encoding='utf-8'))

PRODUCT = ('피앤비유니티 크리스마스 로얄 파티커튼세트, 샴페인골드, 1세트 · '
           '12,900원(정가 18,900원 31% 할인 · 웰컴백 쿠폰가 11,900원) · '
           '상품평 2,148개 · 로켓배송 무료배송 · 12/15(화) 도착 · 12-14 16:00 실화면 확인')

new_contents = [
    {
        "id": "youtube-42",
        "platform": "유튜브 쇼츠",
        "platform_key": "youtube",
        "kind": ("숏폼 · 0:10(운영자 직접 제작 720×1280) · 아동용 아님 · 검사 문제 없음 · "
                 "공개(12-14 16:1x) · 설명글에 구성·가격·배송·상품평·제휴링크·대가성 문구·해시태그"
                 "(6초 인증 전이라 링크 클릭 불가) · 제휴링크+대가성 문구 댓글 등록(상단 고정은 전화번호 인증 한도로 불가) · "
                 + PRODUCT),
        "title": "유튜브 ㊷ 집에서 크리스마스 파티 준비해요? | 로얄 파티커튼세트 12,900원",
        "url": "https://youtube.com/shorts/2tTtDzSdQfQ",
    },
    {
        "id": "tiktok-42",
        "platform": "틱톡",
        "platform_key": "tiktok",
        "kind": ("숏폼 · 0:10 · 캡션에 훅·제품·구성·가격·해시태그 · 게시 직후 '콘텐츠 검토 중'에 공개범위가 '나만'으로 잡혀 "
                 "'모두'로 재설정(16:12) · 제휴링크+대가성 문구 댓글 1건 등록 · " + PRODUCT),
        "title": "틱톡 ㊷ 집에서 크리스마스 파티 준비해요? 🎄 로얄 파티커튼세트 12,900원",
        "url": "https://www.tiktok.com/@kkulpicklog/video/7719054077245574420",
    },
    {
        "id": "threads-42",
        "platform": "스레드",
        "platform_key": "threads",
        "kind": ("스레드 · 본문 1/1 게시 + 2/2 대댓글에 제휴링크·대가성 문구(쿠팡 상품 카드 자동 첨부) · "
                 "대댓글 URL https://www.threads.com/@kkulpicklog/post/Dg65NAqH8Io · 본문 409자(500자 한도, 원고 423자) · "
                 "영상 첨부 · " + PRODUCT),
        "title": "스레드 ㊷ 집에서 크리스마스 파티 준비해요? | 로얄 파티커튼세트 12,900원",
        "url": "https://www.threads.com/@kkulpicklog/post/Dg65Gh9Ao8j",
    },
]

ids = {c['id'] for c in d['contents']}
d['contents'] = [c for c in d['contents'] if c['id'] not in {x['id'] for x in new_contents}] + new_contents
total = len(d['contents'])

# kpis
for k in d['kpis']:
    if k['id'] == 'contents':
        k['value'] = str(total)
        k['sub'] = ("블로그 17 · 스레드 38 · 숏폼 91 (17·18탄 블로그 미발행 · 32탄은 도착일 12/23 변경으로 건너뜀 · "
                    "35·39·42탄은 운영자 직접 제작 10초 영상 그대로 · 41탄은 12-14 오전 유튜브·틱톡, 14:35 스레드 발행)")

# content_mix
for m in d['content_mix']:
    if m['label'] == '블로그':
        m['value'] = 17
    elif m['label'] == '스레드':
        m['value'] = 38
    elif m['label'].startswith('숏폼'):
        m['value'] = 91

# platform_status
for p in d['platform_status']:
    if p['name'].startswith('유튜브'):
        p['detail'] = ("12-14 16:1x 42탄 크리스마스 로얄 파티커튼세트(운영자 제작 10초) 공개 업로드 완료 — "
                       "https://youtube.com/shorts/2tTtDzSdQfQ · 아동용 아님·검사 문제 없음 · 설명글에 제휴링크+대가성 문구, "
                       "링크는 6초 인증 전이라 클릭 불가, 댓글 등록(상단 고정 불가). 채널 꿀픽로그(UC8oRaEHQqhnaTfu1Y0HSjzA)·구독자 2·동영상 37개·"
                       "공개 누적 조회 9,894회(12-14 07:28 기준). 맞춤 썸네일·댓글 상단 고정은 전화번호 인증 한도로 불가.")
    elif p['name'] == '틱톡':
        p['detail'] = ("12-14 16:1x 42탄 게시 — https://www.tiktok.com/@kkulpicklog/video/7719054077245574420 · "
                       "게시 직후 '나만'으로 잡혀 '모두'로 재설정 · 제휴링크+대가성 문구 댓글 1건. "
                       "12-14 07:29 기준 팔로워 2·좋아요 30·동영상 37개·누적 조회 3,643회.")
    elif p['name'] == '스레드':
        p['detail'] = ("12-14 16:1x 42탄 게시 — 본문 https://www.threads.com/@kkulpicklog/post/Dg65Gh9Ao8j (409자·영상 첨부) + "
                       "대댓글 https://www.threads.com/@kkulpicklog/post/Dg65NAqH8Io (제휴링크·대가성 문구, 쿠팡 상품 카드 자동 첨부). "
                       "오전 스플래시 장애 없이 홈·작성창 정상 로드. 프로필·인사이트는 여전히 미렌더로 팔로워 수 미확인.")

# checklist
d['checklist'] = [c for c in d['checklist'] if c['id'] != 'pub-42']
d['checklist'].insert(0, {
    "id": "pub-42",
    "task": "42탄 크리스마스 로얄 파티커튼세트 3채널 발행 — 완료(12-14 16:05~16:13)",
    "detail": ("유튜브 2tTtDzSdQfQ(공개·아동용 아님·0:10) · 틱톡 7719054077245574420('모두'로 재설정, 댓글 1) · "
               "스레드 Dg65Gh9Ao8j + 대댓글 Dg65NAqH8Io(쿠팡 상품 카드 첨부). "
               "제휴 단축 링크 https://link.coupang.com/a/jtct8POC1Q (trac_lptag=AF4636659 · trac_ctag=6186460375). "
               "12,900원(정가 18,900원 31%↓, 쿠폰가 11,900원) · 상품평 2,148개 · 로켓배송 · 12/15(화) 도착 — 원고·영상 자막 가격 일치."),
    "urgent": False,
    "done": True,
})

# meta
d['meta']['updated_at'] = '2026-12-14'
d['meta']['updated_label'] = '2026년 12월 14일 16:15 기준'
d['meta']['note'] = d['meta']['note'] + (
    " 12-14 16:05~16:13 42탄(피앤비유니티 크리스마스 로얄 파티커튼세트, 샴페인골드, 1세트 — "
    "12,900원·정가 18,900원 31% 할인·웰컴백 쿠폰가 11,900원·상품평 2,148개·로켓배송 무료·12/15 도착) "
    "유튜브·틱톡·스레드 3채널 발행 — 유튜브 https://youtube.com/shorts/2tTtDzSdQfQ, "
    "틱톡 https://www.tiktok.com/@kkulpicklog/video/7719054077245574420 (게시 직후 '나만' → '모두'), "
    "스레드 https://www.threads.com/@kkulpicklog/post/Dg65Gh9Ao8j + 대댓글 Dg65NAqH8Io. "
    "영상은 운영자 직접 제작 720×1280·10.0초 원본 그대로, 영상 자막 가격(12,900원)과 실시간 판매가 일치. "
    "누적 콘텐츠 143 → 146건(블로그 17 · 스레드 38 · 숏폼 91)."
)

json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('total contents:', total)
print('mix:', [(m['label'], m['value']) for m in d['content_mix']])
print('kpi contents:', [k['value'] for k in d['kpis'] if k['id'] == 'contents'])
print('checklist head:', d['checklist'][0]['id'])
