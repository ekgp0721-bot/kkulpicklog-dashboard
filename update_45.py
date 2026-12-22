#!/usr/bin/env python3
"""45탄 오설록 블루밍 티 기프트 세트 발행 반영 (2026-12-22).

틱톡·스레드 2채널 발행분을 반영한다(유튜브는 스튜디오 업로드가 13%에서 두 번 멈춰 미발행).

가격은 28,670원(정가 29,670원 · 3% 할인) · 와우쿠폰 27,670원(12-20 실화면) ·
로켓배송 무료 · 내일(수) 12/23 도착으로 도착일을 보정해 카드·블로그 이미지·쇼츠를 재렌더한 뒤 발행한 값이다.
"""
import json

P = 'data.json'
d = json.load(open(P, encoding='utf-8'))

PRODUCT = ('오설록 블루밍 티 기프트 세트, 티백 9종 x 4p, 1세트 · '
           '28,670원(정가 29,670원 · 3% 할인) · 와우쿠폰 27,670원(12-20 실화면) · '
           '상품평 4,486개 · 별점 5.0 · 로켓배송 무료 · 내일(수) 12/23 도착 · 소비기한 2027-11-18 이후 · '
           '12-20 12:12 쿠팡 실화면 확인가 + 12-22 09:1x 가격추적 4곳(굿Buy·바이찬스·폴센트·타이밍) 28,670원 교차 확인')

new_contents = [
    {
        "id": "tiktok-45",
        "platform": "틱톡",
        "platform_key": "tiktok",
        "kind": ("숏폼 · 0:34.80 · 캡션에 훅·제품·가격·해시태그·대가성 문구 · 공개범위 '모두' 확인 · "
                 "댓글에 제휴링크+대가성 문구 등록 · " + PRODUCT),
        "title": "틱톡 ㊺ 크리스마스 선물 고민 끝 | 오설록 블루밍 티 기프트 9종 36티백 28,670원",
        "url": "https://www.tiktok.com/@kkulpicklog/video/7721915565572410644",
    },
    {
        "id": "threads-45",
        "platform": "스레드",
        "platform_key": "threads",
        "kind": ("스레드 · 본문 1/1 게시(영상 첨부, 402자) + 대댓글에 제휴링크·대가성 문구(쿠팡 상품 카드 자동 첨부) · "
                 "대댓글 https://www.threads.com/@kkulpicklog/post/DhOwaW4H-db · " + PRODUCT),
        "title": "스레드 ㊺ 크리스마스 선물 차 세트 고민되면 | 오설록 블루밍 티 기프트 9종 36티백 28,670원",
        "url": "https://www.threads.com/@kkulpicklog/post/DhOwM2rgiit",
    },
]

new_ids = {c['id'] for c in new_contents}
d['contents'] = [c for c in d['contents'] if c['id'] not in new_ids] + new_contents
total = len(d['contents'])

# 직전 집계(12-22 07:50: 블로그 17 · 스레드 41 · 숏폼 95, 총 153)에서 증감
blog = 17
threads = 41 + sum(1 for c in new_contents if c['platform_key'] == 'threads')
shorts = 95 + sum(1 for c in new_contents if c['platform_key'] in ('youtube', 'tiktok'))
assert blog + threads + shorts == total

add_tail = (" · 45탄은 12-22 09:1x 틱톡·스레드 발행(유튜브는 업로드 13%에서 두 번 멈춰 미발행) "
            "— 오설록 블루밍 티 28,670원")

for k in d['kpis']:
    if k['id'] == 'contents':
        k['value'] = str(total)
        sub = k['sub']
        sub = sub.replace("블로그 17 · 스레드 41 · 숏폼 95 (", f"블로그 {blog} · 스레드 {threads} · 숏폼 {shorts} (")
        if add_tail not in sub:
            sub = sub[:-1] + add_tail + ")" if sub.endswith(")") else sub + add_tail
        k['sub'] = sub

for m in d['content_mix']:
    if m['label'] == '블로그':
        m['value'] = blog
    elif m['label'] == '스레드':
        m['value'] = threads
    elif m['label'].startswith('숏폼'):
        m['value'] = shorts

tt_note = (" 12-22 09:1x 45탄 게시 — https://www.tiktok.com/@kkulpicklog/video/7721915565572410644 · "
           "업로드 직후 공개범위가 '나만'으로 잡혀 '모두'로 변경 확인 · 캡션에 가격·해시태그·대가성 문구 · "
           "댓글 1건 등록(제품·가격·내일(수) 12/23 도착·제휴링크·대가성 문구).")
th_note = (" 12-22 09:2x 45탄 게시 — 본문 https://www.threads.com/@kkulpicklog/post/DhOwM2rgiit (402자·영상 첨부) + "
           "대댓글 https://www.threads.com/@kkulpicklog/post/DhOwaW4H-db (제휴링크·대가성 문구, 쿠팡 상품 카드 자동 첨부). "
           "최신 게시물 45탄.")
yt_note = (" 12-22 09:2x~09:4x 45탄 업로드 시도 — 구글 세션 만료로 재로그인 후 본인 인증 팝업이 떠 사용자 확인을 "
           "기다렸으나 응답이 없었고, 꿀픽로그 채널(UC8oRaEHQqhnaTfu1Y0HSjzA) 스튜디오에서 두 번 업로드했으나 "
           "둘 다 13%에서 정체돼(44탄과 같은 증상) 취소·미발행. 제목·설명·아동용 아님 설정값은 "
           "work/kkulpicklog-45/copy/shorts45.md 에 준비됨.")

for p in d['platform_status']:
    if p['name'].startswith('유튜브'):
        if yt_note.strip() not in p['detail']:
            p['detail'] += yt_note
    elif p['name'] == '틱톡':
        if '45탄 게시' not in p['detail']:
            p['detail'] += tt_note
    elif p['name'] == '스레드':
        if '45탄 게시' not in p['detail']:
            p['detail'] += th_note

d['checklist'] = [c for c in d['checklist'] if c['id'] != 'pub-45']
d['checklist'].insert(0, {
    "id": "pub-45",
    "task": "45탄 오설록 블루밍 티 기프트 세트 — 틱톡·스레드 발행 완료, 유튜브 미발행(업로드 13%에서 두 번 멈춤)",
    "detail": ("틱톡 https://www.tiktok.com/@kkulpicklog/video/7721915565572410644('모두', 댓글 1) · "
               "스레드 DhOwM2rgiit + 대댓글 DhOwaW4H-db(쿠팡 상품 카드) · "
               "유튜브는 스튜디오 업로드가 13%에서 두 번 멈춰 미발행(제목·설명 준비 완료, Google 본인 인증 팝업 응답 없음) · "
               "제휴 단축 링크 https://link.coupang.com/a/jCTpusu4yr. "
               "28,670원(정가 29,670원·3% 할인) · 와우쿠폰 27,670원(12-20 실화면) · 상품평 4,486개 · 로켓배송 무료 · "
               "내일(수) 12/23 도착 — 도착일을 12-22 기준으로 보정해 카드·블로그 이미지·쇼츠를 재렌더해 발행. "
               "쿠팡 상품 페이지가 이 환경에서 403이라 12-22 09:1x 가격추적 4곳(굿Buy·바이찬스·폴센트·타이밍)에서 "
               "28,670원·로켓배송을 교차 확인하고 쿠팡 베스트셀러 색인의 '내일(수) 도착'으로 도착일을 정함."),
    "urgent": True,
    "done": False,
})

d.setdefault('meta', {})
d['meta']['updated_at'] = '2026-12-22'
d['meta']['updated_label'] = '2026년 12월 22일 10:00 기준'
if '45탄' not in d['meta']['note']:
    d['meta']['note'] = d['meta']['note'] + (
        " 12-22 09:1x~09:3x 45탄(오설록 블루밍 티 기프트 세트 — 28,670원·정가 29,670원·3% 할인·"
        "와우쿠폰 27,670원(12-20 실화면)·상품평 4,486개·로켓배송·내일(수) 12/23 도착) 틱톡 "
        "https://www.tiktok.com/@kkulpicklog/video/7721915565572410644, 스레드 "
        "https://www.threads.com/@kkulpicklog/post/DhOwM2rgiit + 대댓글 DhOwaW4H-db 발행. "
        "유튜브는 스튜디오 업로드가 13%에서 두 번 멈춰 미발행(제목·설명·아동용 아님 설정값 준비됨). "
        f"누적 콘텐츠 {total}건(블로그 {blog} · 스레드 {threads} · 숏폼 {shorts}).")

json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('total contents:', total)
print('mix:', [(m['label'], m['value']) for m in d['content_mix']])
print('kpi contents:', [k['value'] for k in d['kpis'] if k['id'] == 'contents'])
print('kpi sub:', [k['sub'] for k in d['kpis'] if k['id'] == 'contents'][0][-200:])
print('checklist head:', d['checklist'][0]['id'], d['checklist'][0]['done'], d['checklist'][0]['urgent'])
