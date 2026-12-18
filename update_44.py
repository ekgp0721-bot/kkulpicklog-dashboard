#!/usr/bin/env python3
"""44탄 치이카와 입체 봉봉스티커 4개 세트 발행 반영 (2026-12-18).

사용: python3 update_44.py [--youtube]
  --youtube 를 주면 유튜브 발행분까지 3채널로 반영한다. 없으면 틱톡·스레드만(2채널) 반영.

가격은 8,070원(정가 9,070원 · 1,000원 웰컴백 쿠폰, 쿠폰 12/14~12/20)으로
카드·블로그 이미지·쇼츠 자막·TTS를 재렌더한 뒤 발행한 값이다.
"""
import json
import sys

P = 'data.json'
d = json.load(open(P, encoding='utf-8'))
with_yt = '--youtube' in sys.argv

PRODUCT = ('치이카와 입체 봉봉스티커 4개 세트 다꾸 데코 먼작귀 · '
           '8,070원(정가 9,070원 · 1,000원 웰컴백 쿠폰 적용가, 쿠폰 없으면 9,070원 · 쿠폰 12/14~12/20) · '
           '상품평 177개 · 무료배송 순차배송(내일 도착) · 중국 OEM·정품 라이선스 아님 · '
           '12-15 07:44 쿠팡 실화면 확인가 + 12-18 가격추적 최저옵션 9,060원 교차 확인')

new_contents = []

if with_yt:
    new_contents.append({
        "id": "youtube-44",
        "platform": "유튜브 쇼츠",
        "platform_key": "youtube",
        "kind": ("숏폼 · 0:32(32.13초 TTS 내레이션 10컷) · 아동용 아님 · 공개 · "
                 "설명글에 제품·가격·스펙·단점·제휴링크·대가성 문구·해시태그(6초 인증 전이라 링크 클릭 불가) · " + PRODUCT),
        "title": "유튜브 ㊹ 낱개 3,900원인데 4장 세트는 8,070원 | 치이카와 입체 봉봉스티커",
        "url": "https://youtube.com/shorts/9E8ECUbAkew",
    })

new_contents += [
    {
        "id": "tiktok-44",
        "platform": "틱톡",
        "platform_key": "tiktok",
        "kind": ("숏폼 · 0:32 · 캡션에 훅·제품·가격·해시태그·대가성 문구 · 공개범위 '모두'로 게시 확인 · " + PRODUCT),
        "title": "틱톡 ㊹ 낱개로 사면 한 장 3,900원인데 4장 세트는 8,070원 🐹 치이카와 봉봉스티커",
        "url": "https://www.tiktok.com/@kkulpicklog/video/7720448309277609237",
    },
    {
        "id": "threads-44",
        "platform": "스레드",
        "platform_key": "threads",
        "kind": ("스레드 · 본문 1/1 게시(영상 첨부, 382자) + 대댓글에 제휴링크·대가성 문구(쿠팡 상품 카드 자동 첨부) · "
                 "대댓글 https://www.threads.com/@kkulpicklog/post/DhEkjQon0TK · " + PRODUCT),
        "title": "스레드 ㊹ 다꾸 스티커, 낱개로 사면 손해예요 | 봉봉스티커 4종 세트 8,070원",
        "url": "https://www.threads.com/@kkulpicklog/post/DhEkberguMv",
    },
]

new_ids = {c['id'] for c in new_contents}
d['contents'] = [c for c in d['contents'] if c['id'] not in new_ids] + new_contents
total = len(d['contents'])

# 콘텐츠 목록에 블로그 전체가 실려 있지 않아 직전 집계(블로그 17 · 스레드 39 · 숏폼 93, 총 149)에서 증감시킨다.
blog = 17
threads = 39 + sum(1 for c in new_contents if c['platform_key'] == 'threads')
shorts = 93 + sum(1 for c in new_contents if c['platform_key'] in ('youtube', 'tiktok'))

yt_tail = (" · 44탄은 12-18 10:22~10:4x 유튜브·틱톡·스레드 발행 — 치이카와 봉봉스티커 8,070원" if with_yt
           else " · 44탄은 12-18 10:22 틱톡·10:3x 스레드 발행(유튜브는 업로드 13%에서 멈춰 미발행) — 치이카와 봉봉스티커 8,070원")

for k in d['kpis']:
    if k['id'] == 'contents':
        k['value'] = str(total)
        k['sub'] = (f"블로그 {blog} · 스레드 {threads} · 숏폼 {shorts} (17·18탄 블로그 미발행 · "
                    "32탄은 도착일 12/23 변경으로 건너뜀 · 35·39·42탄은 운영자 직접 제작 10초 영상 그대로 · "
                    "41탄은 12-14 오전 유튜브·틱톡, 14:35 스레드 발행 · "
                    "43탄은 12-15 08:2x~09:1x 유튜브·틱톡·스레드 발행" + yt_tail + ")")

for m in d['content_mix']:
    if m['label'] == '블로그':
        m['value'] = blog
    elif m['label'] == '스레드':
        m['value'] = threads
    elif m['label'].startswith('숏폼'):
        m['value'] = shorts

for p in d['platform_status']:
    if p['name'].startswith('유튜브'):
        if with_yt:
            p['detail'] = ("12-18 10:3x 44탄 치이카와 입체 봉봉스티커 4개 세트 공개 업로드 — https://youtube.com/shorts/9E8ECUbAkew · "
                           "아동용 아님 · 설명글에 제품·가격·스펙·단점·제휴링크·대가성 문구·해시태그(6초 인증 전이라 링크 클릭 불가). "
                           "채널 꿀픽로그(UC8oRaEHQqhnaTfu1Y0HSjzA) 확인 후 업로드. ")
        else:
            p['detail'] = ("12-18 10:2x~10:5x 44탄 업로드 시도 — 구글 세션 만료로 꿀픽로그 유튜브 계정 재로그인 후 "
                           "꿀픽로그 채널(UC8oRaEHQqhnaTfu1Y0HSjzA) 스튜디오에서 동영상 업로드를 두 번 시도했으나 "
                           "둘 다 13%에서 멈춰(약 1MB) 업로드가 끝나지 않아 발행하지 못했다. 같은 시간 틱톡·스레드는 정상 게시. "
                           "제목·설명·아동용 아님 설정값은 work/kkulpicklog-44/copy/shorts44.md 에 그대로 있다. ")

    elif p['name'] == '틱톡':
        p['detail'] = ("12-18 10:22 44탄 게시 — https://www.tiktok.com/@kkulpicklog/video/7720448309277609237 · "
                       "공개범위 '모두' 확인(이번에는 '나만'으로 잡히지 않음) · 캡션에 가격·해시태그·대가성 문구. "
                       "영상 단독 페이지(/video/)가 이 브라우저에서 403이라 댓글 링크 등록은 못 했고, 캡션의 '프로필 링크' 안내로 대체.")
    elif p['name'] == '스레드':
        p['detail'] = ("12-18 10:3x 44탄 게시 — 본문 https://www.threads.com/@kkulpicklog/post/DhEkberguMv (382자·영상 첨부) + "
                       "대댓글 https://www.threads.com/@kkulpicklog/post/DhEkjQon0TK (제휴링크·대가성 문구, 쿠팡 상품 카드 자동 첨부). "
                       "줄바꿈·불릿 그대로 게시됨.")

d['checklist'] = [c for c in d['checklist'] if c['id'] not in ('pub-44-price', 'pub-44')]
yt_task = ("44탄 치이카와 입체 봉봉스티커 4개 세트 3채널 발행 — 완료(12-18 10:3x)" if with_yt
           else "44탄 치이카와 입체 봉봉스티커 — 틱톡·스레드 발행 완료, 유튜브 미발행(업로드 13%에서 멈춤)")
d['checklist'].insert(0, {
    "id": "pub-44",
    "task": yt_task,
    "detail": ("틱톡 https://www.tiktok.com/@kkulpicklog/video/7720448309277609237('모두') · "
               "스레드 DhEkberguMv + 대댓글 DhEkjQon0TK(쿠팡 상품 카드) · " +
               ("유튜브 https://youtube.com/shorts/9E8ECUbAkew(공개·아동용 아님) · " if with_yt
                else "유튜브는 스튜디오 업로드가 13%에서 두 번 멈춰 미발행(제목·설명 준비 완료) · ") +
               "제휴 단축 링크 https://link.coupang.com/a/jtQp7pCvrE. "
               "8,070원(정가 9,070원·웰컴백 쿠폰 1,000원, 쿠폰 12/14~12/20) · 상품평 177개 · 무료배송·내일 도착 — "
               "카드·블로그 이미지·쇼츠 자막·TTS를 8,070원으로 재렌더해 발행. "
               "상품 페이지가 12-16부터 이 환경에서 차단돼 12-15 07:44 실화면 값과 12-18 가격추적 최저옵션 9,060원으로 교차 확인."),
    "urgent": not with_yt,
    "done": with_yt,
})

d.setdefault('meta', {})
d['meta']['updated_at'] = '2026-12-18'
d['meta']['updated_label'] = '2026년 12월 18일 11:00 기준'
d['meta']['note'] = d['meta']['note'] + (
    " 12-18 10:22~10:3x 44탄(치이카와 입체 봉봉스티커 4개 세트 — 8,070원·정가 9,070원·웰컴백 쿠폰 1,000원·"
    "상품평 177개·무료배송 내일 도착) 틱톡 https://www.tiktok.com/@kkulpicklog/video/7720448309277609237, "
    "스레드 https://www.threads.com/@kkulpicklog/post/DhEkberguMv + 대댓글 DhEkjQon0TK 발행. "
    + ("유튜브 https://youtube.com/shorts/9E8ECUbAkew 공개 발행. " if with_yt
       else "유튜브는 스튜디오 업로드가 13%에서 두 번 멈춰 미발행(제목·설명·아동용 아님 설정값 준비됨). ")
    + f"누적 콘텐츠 {total}건(블로그 {blog} · 스레드 {threads} · 숏폼 {shorts})."
)

json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('total contents:', total)
print('mix:', [(m['label'], m['value']) for m in d['content_mix']])
print('kpi contents:', [k['value'] for k in d['kpis'] if k['id'] == 'contents'])
print('checklist head:', d['checklist'][0]['id'], d['checklist'][0]['done'])
